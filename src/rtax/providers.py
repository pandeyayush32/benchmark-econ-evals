"""One call signature across providers. Returns text plus everything the cost meter needs."""
from __future__ import annotations

import os
import time
from dataclasses import dataclass, asdict

from dotenv import load_dotenv

from .prices import load as load_prices, cost_usd

load_dotenv()


@dataclass
class Completion:
    model: str
    text: str
    input_tokens: int          # uncached, full-price input
    cached_input_tokens: int   # served from cache
    cache_write_tokens: int    # written to cache (Anthropic only)
    output_tokens: int         # includes reasoning where the provider bills it as output
    reasoning_tokens: int      # subset of output_tokens, 0 if provider does not report
    latency_s: float
    stop_reason: str
    cost_usd: float
    response_id: str

    def as_dict(self):
        return asdict(self)


def provider_of(model: str) -> str:
    return load_prices()[model].provider


def complete(model: str, system: str, user: str, *, max_tokens: int = 16000,
             effort: str | None = None, temperature: float | None = None) -> Completion:
    prov = provider_of(model)
    t0 = time.perf_counter()
    if prov == "anthropic":
        c = _anthropic(model, system, user, max_tokens, effort)
    elif prov == "openai":
        c = _openai(model, system, user, max_tokens, effort)
    elif prov == "google":
        c = _google(model, system, user, max_tokens)
    else:
        raise ValueError(prov)
    c.latency_s = round(time.perf_counter() - t0, 3)
    c.cost_usd = cost_usd(model, c.input_tokens, c.cached_input_tokens,
                          c.cache_write_tokens, c.output_tokens)
    return c


def _anthropic(model, system, user, max_tokens, effort) -> Completion:
    import anthropic
    client = anthropic.Anthropic()
    kwargs = dict(
        model=model,
        max_tokens=max_tokens,
        # Reference files are identical across the N attempts on a task; they sit in `system`
        # so the whole prefix caches. Only the attempt-specific user turn varies.
        system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
        messages=[{"role": "user", "content": user}],
    )
    if effort:
        kwargs["output_config"] = {"effort": effort}
    with client.messages.stream(**kwargs) as stream:
        r = stream.get_final_message()
    text = "".join(b.text for b in r.content if getattr(b, "type", "") == "text")
    u = r.usage
    return Completion(
        model=model, text=text,
        input_tokens=u.input_tokens,
        cached_input_tokens=u.cache_read_input_tokens or 0,
        cache_write_tokens=u.cache_creation_input_tokens or 0,
        output_tokens=u.output_tokens,
        reasoning_tokens=0,  # Anthropic bills thinking inside output_tokens, not broken out
        latency_s=0.0, stop_reason=r.stop_reason or "", cost_usd=0.0, response_id=r.id,
    )


def _openai(model, system, user, max_tokens, effort) -> Completion:
    from openai import OpenAI
    client = OpenAI()
    kwargs = dict(
        model=model,
        instructions=system,
        input=user,
        max_output_tokens=max_tokens,
    )
    if effort:
        kwargs["reasoning"] = {"effort": effort}
    r = client.responses.create(**kwargs)
    u = r.usage
    cached = getattr(getattr(u, "input_tokens_details", None), "cached_tokens", 0) or 0
    reasoning = getattr(getattr(u, "output_tokens_details", None), "reasoning_tokens", 0) or 0
    return Completion(
        model=model, text=r.output_text,
        input_tokens=u.input_tokens - cached,
        cached_input_tokens=cached,
        cache_write_tokens=0,
        output_tokens=u.output_tokens,
        reasoning_tokens=reasoning,
        latency_s=0.0, stop_reason=getattr(r, "status", "") or "", cost_usd=0.0, response_id=r.id,
    )


def _google(model, system, user, max_tokens) -> Completion:
    from google import genai
    from google.genai import types
    client = genai.Client(api_key=os.environ["GOOGLE_API_KEY"])
    r = client.models.generate_content(
        model=model, contents=user,
        config=types.GenerateContentConfig(system_instruction=system, max_output_tokens=max_tokens),
    )
    u = r.usage_metadata
    cached = getattr(u, "cached_content_token_count", 0) or 0
    thoughts = getattr(u, "thoughts_token_count", 0) or 0
    return Completion(
        model=model, text=r.text or "",
        input_tokens=(u.prompt_token_count or 0) - cached,
        cached_input_tokens=cached,
        cache_write_tokens=0,
        output_tokens=(u.candidates_token_count or 0) + thoughts,
        reasoning_tokens=thoughts,
        latency_s=0.0, stop_reason=str(r.candidates[0].finish_reason) if r.candidates else "",
        cost_usd=0.0, response_id=getattr(r, "response_id", "") or "",
    )
