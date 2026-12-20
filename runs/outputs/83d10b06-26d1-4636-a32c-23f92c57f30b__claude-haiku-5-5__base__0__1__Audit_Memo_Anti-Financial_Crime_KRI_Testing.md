# Audit Memo: Anti-Financial Crime Risk Metrics – Q2 and Q3 2024 Sample Testing

## 1. Scope and Limitations

- **Source data:** "Population v2.xlsx", Sheet1. The file provided to me is truncated after row 669 (No. 669, Willett Bank Jakarta, Fund Services). **Rows 670 onwards were not available.** All sampling, variance work and observations below relate to rows 1–669 only.
- **Column mapping:** The assignment refers to Q2 and Q3 in columns H and I. In the source file, Q3 2024 KRI is in **column G** and Q2 2024 KRI is in **column H**. I have used the actual layout: variance is calculated as (Q3 − Q2) / |Q2|, which is shown in columns I (absolute change) and J (% variance) and the sample flag is in column K in the Sample workbook.
- **Full-population annotation:** The Population sheet cannot be fully annotated (columns I–K) until the complete file is provided. The same formulas in the Sample workbook can be applied to the full file.
- **Criteria not testable on the visible data:** The following criteria could not be satisfied from rows 1–669 because the named entities or metrics do not appear in the visible data:
  - CB Cash Italy, CB Trade Finance Brazil, IB Debt Markets Luxembourg, PB EMEA UAE
  - Trade Finance business
  - Pakistan and UAE
  - Metrics "A1" and "C1" (no metric IDs of this form exist in the file; the reference may be to a cell address or a different identifier, and needs client confirmation)
  
  The selection must be re-run on the full population to address these before the sample is finalised.

## 2. Sample Size (90% confidence, 10% tolerable error)

| Step | Parameter | Value |
|---|---|---|
| 1 | Confidence level | 90% |
| 2 | Tolerable error rate | 10% |
| 3 | Expected errors | 0 |
| 4 | Reliability factor (Poisson, 0 expected errors) | 2.31 |
| 5 | Base sample size = 2.31 / 0.10 | 23.1 |
| 6 | Rounded up | **24** |
| 7 | FPC check (N ≥ 669): 24 / (1 + 24/669) | 23.2 → 24 |
| 8 | **Statistical minimum sample size** | **24** |

The finite population correction does not reduce the sample below 24 for any population of 669 or more. The full workings are in the "Sample Size Calculation" tab of Sample.xlsx.

## 3. Selected Sample (26 items)

The 24-item statistical minimum has been supplemented with 2 risk-based items. The total of 26 is the sample tested. Each item meets at least one criterion.

| No | Entity / Sub-Division | KRI | Q2 → Q3 | Variance | Criteria |
|---|---|---|---|---|---|
| 3 | AM Australia – Asset Management | Total Transactions | 0 → 0 | n/a | Zero both quarters |
| 18 | Sydney – Corporate Loans | Total clients | 186 → 63 | −66.1% | >20% |
| 29 | Sydney – Corporate Loans | Wires – value | 15.67m → 23.91m | +52.5% | >20% |
| 40 | Sydney – Sales | Wires – volume | 21 → 170 | +709.5% | >20% (exceptional) |
| 44 | Sydney – M&A | HR Clients | 2 → 6 | +200% | >20% |
| 93 | Brussels – Corporate Loans | TF breaches | 4 → 16 | +300% | >20%, TF risk |
| 94 | Brussels – Corporate Loans | PF breaches | 1 → 5 | +400% | >20%, PF risk |
| 109 | Brussels – Marine Finance | Wires – value | 1,117.6m → 482.2m | −56.9% | >20% |
| 131 | Brazil – Marine Finance | Wires – value | 135.3m → 38.3m | −71.7% | >20% |
| 156 | Cayman – Sales | Wires – value | 151.5m → 119.1m | −21.4% | >20%; Cayman Islands |
| 177 | China – Marine Finance | Total clients | 14 → 2,012 | +14,271% | >20% (exceptional) |
| 195 | China – Syndicated Lending | PF breaches | 4 → 0 | −100% | >20%; Syndicated Lending |
| 205 | China – Fund Services | PF breaches | 20 → 1 | −95% | >20%; Fund Services |
| 219 | China – Trading | Wires – volume | 85 → 6 | −92.9% | >20%; Trading |
| 245 | Prague – Corporate Loans | TF breaches | 1 → 7 | +600% | >20% (exceptional) |
| 280 | Paris – Corporate Loans | Wires – volume | 224,014 → 826,363 | +268.9% | >20% |
| 328 | Paris – Retail Europe | Transactions with Russia – value | 0 → 0 | n/a | Zero both quarters; Retail Europe |
| 350 | Athens – Correspondent Banking | TF breaches | 269 → 215 | −20.1% | >20%; CB Greece |
| 351 | Athens – Correspondent Banking | PF breaches | 95 → 27 | −71.6% | >20%; CB Greece |
| 356 | Athens – Correspondent Banking | Prohibited countries – value | 1.96m → 0 | −100% | >20%; Correspondent Banking |
| 364 | Spain – Marine Finance | MR Clients | 62 → 4,154 | +6,600% | >20% (exceptional) |
| 400 | Spain – Equity Markets | TF breaches | 9 → 14 | +55.6% | >20%; Equity Markets |
| 414 | Spain – Trading | Wires – value | 706.0m → 2,307.4m | +226.8% | >20% |
| 459 | HK – Asset Management | PF breaches | 24 → 31 | +29.2% | >20%; AM |
| 497 | HK – Trading | Value of transactions | 7.16m → 31.58m | +341.1% | >20% (exceptional) |
| 520 | HK – Retail APAC | Transactions with Russia – value | 0 → 0 | n/a | Zero both quarters; Retail APAC |

Note: Q2 values are shown in the "Q2 → Q3" column in the order Q2 → Q3 for readability. The Sample workbook holds the exact source values.

## 4. Criteria Coverage

| Criterion | Status | Samples |
|---|---|---|
| >20% variance (emphasis on exceptional changes) | Met | 18, 29, 40, 44, 93, 94, 109, 131, 156, 177, 195, 205, 219, 245, 280, 350, 351, 356, 364, 400, 414, 459, 497 |
| CB Cash Italy | **Not met – not in visible data** | – |
| CB Correspondent Banking Greece | Met | 350, 351, 356 |
| IB Debt Markets Luxembourg | **Not met – not in visible data** | – |
| CB Trade Finance Brazil | **Not met – not in visible data** | – |
| PB EMEA UAE | **Not met – not in visible data** | – |
| A1 and C1 | **Not met – identifiers not in file; needs confirmation** | – |
| Zero in both quarters | Met | 3, 328, 520 |
| Trade Finance / Correspondent Banking businesses | Partly met (Correspondent Banking only) | 350, 351, 356 |
| Cayman Islands | Met | 156 |
| Pakistan, UAE | **Not met – not in visible data** | – |
| Divisions: AM, Corporate Bank, Markets, Retail Bank | Met | 3/459; 18–373 group; 40/414/497; 328/520 |
| Sub-Divisions | Met for all visible sub-divisions: Asset Management, Corporate Loans, Marine Finance, Syndicated Lending, Fund Services, Correspondent Banking, Sales, M&A, Trading, Equity Markets, Europe, APAC | See Section 3 |

## 5. Data Quality and Integrity Observations

These should be raised with management, as they may indicate reporting errors that affect the accuracy of the KRIs. They are not conclusions on error.

1. **Duplicated values across legal entities:** Willett Bank Prague (rows 238–269), Budapest (521–552) and Jakarta (644 onwards) report identical figures for several KRIs. For example, Business Income of 31,779,666 (Q3) and 30,880,785 (Q2), and Total clients of 484 / 469, appear for all three. Q2 values for Value of transactions differ across the three (Prague 98.59bn, Budapest 106.59bn), so the duplication is not consistent. The Fund Services Q2 value also differs (Prague 31.13bn, Budapest 35.13bn). This suggests copy-paste or template errors.
2. **Identical client counts across sub-divisions:** Willett Bank HK Markets M&A, Equity Markets and Trading all report Total clients of 176 / 161 with identical HR/MR/LR counts. Similarly, Sydney Markets M&A and Trading both report 139 / 124. This indicates the same population may be counted in multiple sub-divisions or data has been copied across.
3. **Mislabelled KRI:** Sydney Corporate Loans reports "New Products" twice (rows 27–28), with values 0 and 259. One label is likely incorrect.
4. **Negative Business Income:** Markets Sales Sydney (−5.9m Q3, −7.3m Q2) and Retail France (−107,748 Q3) require explanation.
5. **Extreme client movements:** Spain Marine Finance Total clients rose from 1,007 to 16,792 and MR Clients from 62 to 4,154. China Marine Finance Total clients rose from 14 to 2,012. These should be validated to source, since they may reflect onboarding changes or reporting errors.
6. **Breaches reported at high volumes:** TF and PF breaches are reported at high volumes in several entities (e.g., Greece Correspondent Banking TF 269 / 215; Spain Marine Finance TF 390 / 216; HK Syndicated Lending TF 40 / 38). Management should confirm whether these are confirmed breaches or alerts, as the definition affects the KRI.
7. **Sanctions-related values:** Prohibited-country transaction values are reported for Greece Correspondent Banking (Q2 1.96m; Q2 Corporate Loans 5.08m), and India Marine Finance (226,424 Q3; 316,338 Q2). These should be treated as potential sanctions matters and escalated.
8. **Incomplete legal entity name:** Spain entity is recorded as "Willett Bank" with a trailing space and no suffix, which affects entity-level reporting.

## 6. Next Steps

1. Obtain the complete Population file (rows 670 onwards) and annotate columns I–K using the formulas in Sample.xlsx.
2. Re-run the selection to cover CB Cash Italy, CB Trade Finance Brazil, IB Debt Markets Luxembourg, PB EMEA UAE, Pakistan, UAE and the Trade Finance business.
3. Confirm the meaning of metrics "A1" and "C1" with the client and select accordingly.
4. Test the 26 selected items to source (transaction records, client onboarding data and breach logs) for both Q2 and Q3.
5. Obtain management explanations for the observations in Section 5 before concluding on the accuracy of reported KRIs.