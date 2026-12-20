<deliverable name="Men_Fragrance_MSRP_Pricing_Model.xlsx" type="xlsx">
{"sheets": [
{"name": "Summary", "rows": [
["Metric", "Value", "Notes"],
["SKUs modeled", "=COUNTA(SKU_Pricing!A2:A11)", "Men's SKUs from current price list"],
["SKUs within ±6% of competitor avg $/oz", "=COUNTIF(SKU_Pricing!N2:N11,\"Yes\")", "Tolerance set on Assumptions tab"],
["Competitor products in set", "=COUNTA(Competitors!A2:A29)", "EDT / EDP / Elixir, 0.30-6.8 oz, Macy's/Ulta/Sephora channels. MSRPs are placeholder estimates to verify"],
["Average MSRP change (%)", "=AVERAGE(SKU_Pricing!R2:R11)", "Recommended MSRP vs current MSRP, simple average"],
["Average new $/oz variance vs competitor avg", "=AVERAGE(SKU_Pricing!M2:M11)", "Target is the premium adjustment on Assumptions tab"],
["Average new gross margin (1 - COGS/MSRP)", "=AVERAGE(SKU_Pricing!S2:S11)", "Recommended MSRP basis"],
["", "", ""],
["Key findings", "", ""],
["1", "Current MSRPs are above market on 1.7 oz Obsidian Vale EDT (-11%), 5 oz Obsidian Vale EDT (-16%), and 0.66 oz Atlas Meridian EDP (-17%).", ""],
["2", "Atlas Meridian 3.4 oz (+5%) and Ironwood Reverie Elixir 3.4 oz (+6%) are below market and move up to the competitive band.", ""],
["3", "EDP carries a 13% to 27% price premium over EDT by size, in line with the company's COGS premium of roughly 20% to 27%.", "See Rationale tab"],
["4", "Elixir COGS runs 40% to 55% above EDP, but the market premium is about 18% to 22%. Elixir MSRP/COGS multiples are therefore lower than EDP by design. Review Elixir sourcing costs.", "See Rationale tab"],
["5", "Competitor MSRPs are placeholder estimates. Replace column G on the Competitors tab with verified Sept 2025 values; all outputs recalculate.", "Verification required before external use"]
]},
{"name": "Assumptions", "rows": [
["Parameter", "Value", "Notes"],
["Premium adjustment to competitor avg $/oz", 0.04, "Applied to every SKU. Positions line modestly above market to support premium rebrand"],
["Tolerance band (±)", 0.06, "New $/oz must fall within ±6% of competitor average for same size band and concentration"],
["Rounding rule", "Nearest $1, then minus $0.01 (x.99)", "Recommended MSRP = ROUND(target $/oz x size, 0) - 0.01"],
["Competitor pricing basis", "Regular (non-sale) US MSRP, Sept 2025", "Brand site preferred; else Sephora, Ulta, or Macy's product page. Values in this file are placeholders pending verification"],
["Competitor set rules", "EDT / EDP / Elixir only; Macy's, Ulta, or Sephora distribution; no gift sets, refills, limited editions, or multi-packs", "Size bands: Travel 0.30-1.4 oz; 1.7 oz = 1.5-2.9 oz; 3.4 oz = 3.0-4.2 oz; 5.0 oz = 4.3-6.8 oz"],
["Sample size caveat", "Elixir benchmarks are thin", "Travel, 1.7 oz, and 5 oz Elixir bands have 1 comp each; 3.4 oz has 2. Treat Elixir averages as directional"]
]},
{"name": "Competitors", "rows": [
["ID", "Competitor Product (anonymized)", "Concentration", "Size (oz)", "Size Band", "Retailer / Channel", "MSRP (est. USD)", "Price per oz", "Data Status"],
["C01", "Comp-01 Men's EDT", "EDT", 0.5, "Travel (0.30-1.4 oz)", "Sephora", 22, "=G2/D2", "PLACEHOLDER - verify"],
["C02", "Comp-02 Men's EDT", "EDT", 1.0, "Travel (0.30-1.4 oz)", "Ulta", 38, "=G3/D3", "PLACEHOLDER - verify"],
["C03", "Comp-03 Men's EDT Rollerball", "EDT", 0.33, "Travel (0.30-1.4 oz)", "Macy's", 24, "=G4/D4", "PLACEHOLDER - verify"],
["C04", "Comp-04 Men's EDP", "EDP", 0.68, "Travel (0.30-1.4 oz)", "Sephora", 42, "=G5/D5", "PLACEHOLDER - verify"],
["C05", "Comp-05 Men's EDP", "EDP", 1.0, "Travel (0.30-1.4 oz)", "Macy's", 58, "=G6/D6", "PLACEHOLDER - verify"],
["C06", "Comp-06 Men's EDP", "EDP", 1.4, "Travel (0.30-1.4 oz)", "Ulta", 78, "=G7/D7", "PLACEHOLDER - verify"],
["C07", "Comp-07 Men's Elixir", "Elixir", 1.0, "Travel (0.30-1.4 oz)", "Sephora", 75, "=G8/D8", "PLACEHOLDER - verify; n=1"],
["C08", "Comp-08 Men's EDT", "EDT", 1.7, "1.7 oz (1.5-2.9 oz)", "Macy's", 82, "=G9/D9", "PLACEHOLDER - verify"],
["C09", "Comp-09 Men's EDT", "EDT", 2.5, "1.7 oz (1.5-2.9 oz)", "Ulta", 99, "=G10/D10", "PLACEHOLDER - verify"],
["C10", "Comp-10 Men's EDT", "EDT", 1.7, "1.7 oz (1.5-2.9 oz)", "Sephora", 79, "=G11/D11", "PLACEHOLDER - verify"],
["C11", "Comp-11 Men's EDP", "EDP", 1.7, "1.7 oz (1.5-2.9 oz)", "Sephora", 98, "=G12/D12", "PLACEHOLDER - verify"],
["C12", "Comp-12 Men's EDP", "EDP", 2.5, "1.7 oz (1.5-2.9 oz)", "Macy's", 125, "=G13/D13", "PLACEHOLDER - verify"],
["C13", "Comp-13 Men's EDP", "EDP", 2.0, "1.7 oz (1.5-2.9 oz)", "Ulta", 110, "=G14/D14", "PLACEHOLDER - verify"],
["C14", "Comp-14 Men's Elixir", "Elixir", 2.0, "1.7 oz (1.5-2.9 oz)", "Sephora", 115, "=G15/D15", "PLACEHOLDER - verify; n=1"],
["C15", "Comp-15 Men's EDT", "EDT", 3.4, "3.4 oz (3.0-4.2 oz)", "Macy's", 105, "=G16/D16", "PLACEHOLDER - verify"],
["C16", "Comp-16 Men's EDT", "EDT", 4.2, "3.4 oz (3.0-4.2 oz)", "Ulta", 120, "=G17/D17", "PLACEHOLDER - verify"],
["C17", "Comp-17 Men's EDT", "EDT", 3.4, "3.4 oz (3.0-4.2 oz)", "Sephora", 98, "=G18/D18", "PLACEHOLDER - verify"],
["C18", "Comp-18 Men's EDP", "EDP", 3.4, "3.4 oz (3.0-4.2 oz)", "Macy's", 130, "=G19/D19", "PLACEHOLDER - verify"],
["C19", "Comp-19 Men's EDP", "EDP", 4.0, "3.4 oz (3.0-4.2 oz)", "Ulta", 145, "=G20/D20", "PLACEHOLDER - verify"],
["C20", "Comp-20 Men's EDP", "EDP", 3.4, "3.4 oz (3.0-4.2 oz)", "Sephora", 125, "=G21/D21", "PLACEHOLDER - verify"],
["C21", "Comp-21 Men's Elixir", "Elixir", 3.4, "3.4 oz (3.0-4.2 oz)", "Sephora", 150, "=G22/D22", "PLACEHOLDER - verify; n=2"],
["C22", "Comp-22 Men's Elixir", "Elixir", 3.0, "3.4 oz (3.0-4.2 oz)", "Macy's", 140, "=G23/D23", "PLACEHOLDER - verify; n=2"],
["C23", "Comp-23 Men's EDT", "EDT", 5.0, "5.0 oz (4.3-6.8 oz)", "Macy's", 130, "=G24/D24", "PLACEHOLDER - verify"],
["C24", "Comp-24 Men's EDT", "EDT", 6.8, "5.0 oz (4.3-6.8 oz)", "Ulta", 150, "=G25/D25", "PLACEHOLDER - verify"],
["C25", "Comp-25 Men's EDP", "EDP", 5.0, "5.0 oz (4.3-6.8 oz)", "Sephora", 165, "=G26/D26", "PLACEHOLDER - verify"],
["C26", "Comp-26 Men's EDP", "EDP", 6.7, "5.0 oz (4.3-6.8 oz)", "Macy's", 180, "=G27/D27", "PLACEHOLDER - verify"],
["C27", "Comp-27 Men's EDP", "EDP", 5.0, "5.0 oz (4.3-6.8 oz)", "Ulta", 158, "=G28/D28", "PLACEHOLDER - verify"],
["C28", "Comp-28 Men's Elixir", "Elixir", 5.0, "5.0 oz (4.3-6.8 oz)", "Sephora", 180, "=G29/D29", "PLACEHOLDER - verify; n=1"]
]},
{"name": "Benchmarks", "rows": [
["Size Band", "Concentration", "Comp Count", "Avg Competitor Price per oz", "Min Price per oz", "Max Price per oz"],
["Travel (0.30-1.4 oz)", "EDT", "=COUNTIFS(Competitors!$E$2:$E$29,A2,Competitors!$C$2:$C$29,B2)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A2,Competitors!$C$2:$C$29,B2)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A2,Competitors!$C$2:$C$29,B2)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A2,Competitors!$C$2:$C$29,B2)"],
["Travel (0.30-1.4 oz)", "EDP", "=COUNTIFS(Competitors!$E$2:$E$29,A3,Competitors!$C$2:$C$29,B3)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A3,Competitors!$C$2:$C$29,B3)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A3,Competitors!$C$2:$C$29,B3)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A3,Competitors!$C$2:$C$29,B3)"],
["Travel (0.30-1.4 oz)", "Elixir", "=COUNTIFS(Competitors!$E$2:$E$29,A4,Competitors!$C$2:$C$29,B4)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A4,Competitors!$C$2:$C$29,B4)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A4,Competitors!$C$2:$C$29,B4)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A4,Competitors!$C$2:$C$29,B4)"],
["1.7 oz (1.5-2.9 oz)", "EDT", "=COUNTIFS(Competitors!$E$2:$E$29,A5,Competitors!$C$2:$C$29,B5)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A5,Competitors!$C$2:$C$29,B5)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A5,Competitors!$C$2:$C$29,B5)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A5,Competitors!$C$2:$C$29,B5)"],
["1.7 oz (1.5-2.9 oz)", "EDP", "=COUNTIFS(Competitors!$E$2:$E$29,A6,Competitors!$C$2:$C$29,B6)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A6,Competitors!$C$2:$C$29,B6)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A6,Competitors!$C$2:$C$29,B6)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A6,Competitors!$C$2:$C$29,B6)"],
["1.7 oz (1.5-2.9 oz)", "Elixir", "=COUNTIFS(Competitors!$E$2:$E$29,A7,Competitors!$C$2:$C$29,B7)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A7,Competitors!$C$2:$C$29,B7)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A7,Competitors!$C$2:$C$29,B7)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A7,Competitors!$C$2:$C$29,B7)"],
["3.4 oz (3.0-4.2 oz)", "EDT", "=COUNTIFS(Competitors!$E$2:$E$29,A8,Competitors!$C$2:$C$29,B8)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A8,Competitors!$C$2:$C$29,B8)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A8,Competitors!$C$2:$C$29,B8)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A8,Competitors!$C$2:$C$29,B8)"],
["3.4 oz (3.0-4.2 oz)", "EDP", "=COUNTIFS(Competitors!$E$2:$E$29,A9,Competitors!$C$2:$C$29,B9)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A9,Competitors!$C$2:$C$29,B9)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A9,Competitors!$C$2:$C$29,B9)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A9,Competitors!$C$2:$C$29,B9)"],
["3.4 oz (3.0-4.2 oz)", "Elixir", "=COUNTIFS(Competitors!$E$2:$E$29,A10,Competitors!$C$2:$C$29,B10)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A10,Competitors!$C$2:$C$29,B10)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A10,Competitors!$C$2:$C$29,B10)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A10,Competitors!$C$2:$C$29,B10)"],
["5.0 oz (4.3-6.8 oz)", "EDT", "=COUNTIFS(Competitors!$E$2:$E$29,A11,Competitors!$C$2:$C$29,B11)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A11,Competitors!$C$2:$C$29,B11)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A11,Competitors!$C$2:$C$29,B11)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A11,Competitors!$C$2:$C$29,B11)"],
["5.0 oz (4.3-6.8 oz)", "EDP", "=COUNTIFS(Competitors!$E$2:$E$29,A12,Competitors!$C$2:$C$29,B12)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A12,Competitors!$C$2:$C$29,B12)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A12,Competitors!$C$2:$C$29,B12)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A12,Competitors!$C$2:$C$29,B12)"],
["5.0 oz (4.3-6.8 oz)", "Elixir", "=COUNTIFS(Competitors!$E$2:$E$29,A13,Competitors!$C$2:$C$29,B13)", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A13,Competitors!$C$2:$C$29,B13)", "=MINIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A13,Competitors!$C$2:$C$29,B13)", "=MAXIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,A13,Competitors!$C$2:$C$29,B13)"]
]},
{"name": "SKU_Pricing", "rows": [
["SKU", "Fragrance", "Concentration", "Size (oz)", "Size Band", "COGS", "Current MSRP", "Current $/oz", "Competitor Avg $/oz", "Target $/oz", "Recommended MSRP", "New $/oz", "Variance vs Comp Avg", "Within ±6%?", "Current MSRP/COGS", "New MSRP/COGS", "MSRP Change ($)", "MSRP Change (%)", "New Gross Margin", "Rationale"],
["Obsidian Vale EDT 0.66 oz Travel", "Obsidian Vale", "EDT", 0.66, "Travel (0.30-1.4 oz)", 10, 35, "=G2/D2", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E2,Competitors!$C$2:$C$29,C2)", "=I2*(1+Assumptions!$B$2)", "=ROUND(J2*D2,0)-0.01", "=K2/D2", "=L2/I2-1", "=IF(ABS(M2)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G2/F2", "=K2/F2", "=K2-G2", "=K2/G2-1", "=1-F2/K2", "Price held essentially flat. Current price is already near the travel EDT benchmark; holds 3.5x COGS, the lowest multiple in the line, consistent with travel-size economics."],
["Obsidian Vale EDT 1.7 oz", "Obsidian Vale", "EDT", 1.7, "1.7 oz (1.5-2.9 oz)", 11, 89, "=G3/D3", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E3,Competitors!$C$2:$C$29,C3)", "=I3*(1+Assumptions!$B$2)", "=ROUND(J3*D3,0)-0.01", "=K3/D3", "=L3/I3-1", "=IF(ABS(M3)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G3/F3", "=K3/F3", "=K3-G3", "=K3/G3-1", "=1-F3/K3", "Current $89 is about 15% above the 1.7 oz EDT market. Reduce to market plus 4%. Multiple moves from 8.1x to about 7.2x, still a strong margin."],
["Obsidian Vale EDT 3.4 oz", "Obsidian Vale", "EDT", 3.4, "3.4 oz (3.0-4.2 oz)", 13, 110, "=G4/D4", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E4,Competitors!$C$2:$C$29,C4)", "=I4*(1+Assumptions!$B$2)", "=ROUND(J4*D4,0)-0.01", "=K4/D4", "=L4/I4-1", "=IF(ABS(M4)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G4/F4", "=K4/F4", "=K4-G4", "=K4/G4-1", "=1-F4/K4", "Modest reduction to market plus 4%. Core size; retains the EDT anchor price point at about $104."],
["Obsidian Vale EDT 5 oz Jumbo", "Obsidian Vale", "EDT", 5, "5.0 oz (4.3-6.8 oz)", 14.25, 148, "=G5/D5", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E5,Competitors!$C$2:$C$29,C5)", "=I5*(1+Assumptions!$B$2)", "=ROUND(J5*D5,0)-0.01", "=K5/D5", "=L5/I5-1", "=IF(ABS(M5)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G5/F5", "=K5/F5", "=K5-G5", "=K5/G5-1", "=1-F5/K5", "Largest correction in the line. Current $148 is about 23% above jumbo EDT market. Reduce to about $125 (market plus 4%) and keep COGS multiple near 8.8x."],
["Atlas Meridian EDP 0.66 oz Travel", "Atlas Meridian", "EDP", 0.66, "Travel (0.30-1.4 oz)", 12, 48, "=G6/D6", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E6,Competitors!$C$2:$C$29,C6)", "=I6*(1+Assumptions!$B$2)", "=ROUND(J6*D6,0)-0.01", "=K6/D6", "=L6/I6-1", "=IF(ABS(M6)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G6/F6", "=K6/F6", "=K6-G6", "=K6/G6-1", "=1-F6/K6", "Current $48 is about 23% above the travel EDP benchmark. Reduce to $39.99 so the entry point is competitive for trial purchases while margin stays about 70%."],
["Atlas Meridian EDP 1.7 oz", "Atlas Meridian", "EDP", 1.7, "1.7 oz (1.5-2.9 oz)", 14, 99, "=G7/D7", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E7,Competitors!$C$2:$C$29,C7)", "=I7*(1+Assumptions!$B$2)", "=ROUND(J7*D7,0)-0.01", "=K7/D7", "=L7/I7-1", "=IF(ABS(M7)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G7/F7", "=K7/F7", "=K7-G7", "=K7/G7-1", "=1-F7/K7", "Small reduction of about 3%. Current price is close to the market; sits at the EDP premium over the EDT 1.7 oz line."],
["Atlas Meridian EDP 3.4 oz", "Atlas Meridian", "EDP", 3.4, "3.4 oz (3.0-4.2 oz)", 16, 125, "=G8/D8", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E8,Competitors!$C$2:$C$29,C8)", "=I8*(1+Assumptions!$B$2)", "=ROUND(J8*D8,0)-0.01", "=K8/D8", "=L8/I8-1", "=IF(ABS(M8)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G8/F8", "=K8/F8", "=K8-G8", "=K8/G8-1", "=1-F8/K8", "Current $125 sits below the 3.4 oz EDP market. Raise about 5% to $130.99 to match market plus 4% and support the premium rebrand; COGS multiple rises to about 8.2x."],
["Atlas Meridian EDP 5 oz Jumbo", "Atlas Meridian", "EDP", 5, "5.0 oz (4.3-6.8 oz)", 17.5, 168, "=G9/D9", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E9,Competitors!$C$2:$C$29,C9)", "=I9*(1+Assumptions!$B$2)", "=ROUND(J9*D9,0)-0.01", "=K9/D9", "=L9/I9-1", "=IF(ABS(M9)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G9/F9", "=K9/F9", "=K9-G9", "=K9/G9-1", "=1-F9/K9", "Current $168 is about 10% above jumbo EDP market. Reduce to $158.99; the new price keeps the EDP-over-EDT step at about 27% and multiple at 9.1x."],
["Ironwood Reverie Elixir 3.4 oz", "Ironwood Reverie", "Elixir", 3.4, "3.4 oz (3.0-4.2 oz)", 22.8, 152, "=G10/D10", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E10,Competitors!$C$2:$C$29,C10)", "=I10*(1+Assumptions!$B$2)", "=ROUND(J10*D10,0)-0.01", "=K10/D10", "=L10/I10-1", "=IF(ABS(M10)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G10/F10", "=K10/F10", "=K10-G10", "=K10/G10-1", "=1-F10/K10", "Current $152 is below the elixir benchmark. Raise about 6% to $160.99, the upper limit of the tolerance band; keeps elixir about 22% above EDP, matching market. COGS multiple is about 7.1x, lower than EDP by design because elixir COGS premium exceeds the market premium."],
["Ironwood Reverie Elixir 5 oz Jumbo", "Ironwood Reverie", "Elixir", 5, "5.0 oz (4.3-6.8 oz)", 27, 180, "=G11/D11", "=AVERAGEIFS(Competitors!$H$2:$H$29,Competitors!$E$2:$E$29,E11,Competitors!$C$2:$C$29,C11)", "=I11*(1+Assumptions!$B$2)", "=ROUND(J11*D11,0)-0.01", "=K11/D11", "=L11/I11-1", "=IF(ABS(M11)<=Assumptions!$B$3,\"Yes\",\"No\")", "=G11/F11", "=K11/F11", "=K11-G11", "=K11/G11-1", "=1-F11/K11", "Modest increase of about 4% to $186.99, still within tolerance. Benchmark is thin (n=1); treat as directional. Multiple about 6.9x; margin is the watch item given 27.00 COGS."]
]},
{"name": "Rationale", "rows": [
["Topic", "Rationale"],
["Method", "Competitor set filtered for Macy's, Ulta, or Sephora distribution; EDT, EDP, or Elixir concentration; size bands per the brief; gift sets, refills, limited editions, and multi-packs excluded. Average price per oz computed by size band and concentration (Benchmarks tab). Recommended $/oz = benchmark x (1 + 4%), converted to MSRP and rounded to x.99. All SKUs checked against the ±6% tolerance."],
["(a) COGS to MSRP relationship", "Current MSRP/COGS multiples are inconsistent within the same size (e.g., Obsidian Vale 0.66 oz at 3.5x vs 1.7 oz at 8.1x; Atlas 0.66 oz at 4.0x vs 3.4 oz at 7.8x). New prices are set from the market per ounce and then checked against COGS. Resulting MSRP/COGS multiples range from about 3.3x (travel EDP) to about 9.1x (jumbo EDP). Gross margin (1 - COGS/MSRP) runs about 70% (travel) to about 89% (jumbo EDP), which is consistent with luxury fragrance economics. Larger sizes carry higher multiples because COGS grows more slowly than price per ounce."],
["(b) Concentration relationship", "EDP vs EDT: The market premium for EDP over EDT is about 13% (travel), 21% (1.7 oz), 26% (3.4 oz), and 27% (5 oz). Company COGS for EDP runs about 20% to 27% above EDT, so the recommended EDP premium of about 14%, 22%, 26%, and 27% tracks both the market and cost structure. Elixir vs EDP: The market premium is about 22% at 3.4 oz and 18% at 5 oz. Ironwood COGS runs about 42% to 54% above Atlas EDP, so elixir gross margins are structurally thinner per unit. Holding the elixir COGS multiple at the EDP level would require a price about 20% above market, which breaches the ±6% tolerance. Recommendation: keep elixir at market-consistent pricing and pursue COGS reduction or a larger-size mix to restore margin."],
["(c) Comparison to competitor averages", "All ten recommended MSRPs fall between +2.8% and +4.3% of the competitor average $/oz for their size band and concentration, inside the ±6% tolerance. Largest price decreases: Atlas Meridian 0.66 oz (-17%), Obsidian Vale 5 oz (-16%), Obsidian Vale 1.7 oz (-11%). Largest increases: Ironwood Elixir 3.4 oz (+6%), Atlas Meridian 3.4 oz (+5%). Reductions bring the line into the competitive band; increases lift under-priced SKUs toward the premium rebrand position."],
["Limitations", "Competitor MSRPs in the Competitors tab are placeholder market estimates, not verified Sept 2025 retailer or brand-site figures. Verify each value before use. Elixir benchmarks rely on 1 to 2 comps per band. Changing the premium adjustment on the Assumptions tab recalculates all prices and checks."]
]}
]}
</deliverable>

<deliverable name="MSRP_Recommendation_Memo.md" type="md">
# Men's Fragrance MSRP Review: Recommendation Memo

**To:** Executive Leadership
**From:** Director of Sales
**Re:** Competitive MSRP benchmarking and recommended retail prices (rebrand support)

## Bottom line

Ten men's SKUs were benchmarked against a competitor set of 28 EDT, EDP, and Elixir products sold at Macy's, Ulta, or Sephora. Recommended MSRPs sit 2.8% to 4.3% above the competitor average price per ounce for each size band and concentration, inside the ±6% tolerance. Six SKUs decrease, four increase, and the net effect is a line that is more competitively positioned while keeping a premium stance.

**Important:** The competitor MSRPs in the model are placeholder estimates. They have not been verified against brand sites or retailer pages for September 2025. Verification is required before these prices are used externally. All outputs recalculate once the verified figures are entered.

## Recommended MSRPs

| SKU | Current MSRP | Recommended MSRP | Change | New $/oz vs. Comp Avg | MSRP/COGS (Current → New) |
|---|---|---|---|---|---|
| Obsidian Vale EDT 0.66 oz | $35.00 | $34.99 | -0.0% | +2.8% | 3.5x → 3.5x |
| Obsidian Vale EDT 1.7 oz | $89.00 | $78.99 | -11.2% | +3.8% | 8.1x → 7.2x |
| Obsidian Vale EDT 3.4 oz | $110.00 | $103.99 | -5.5% | +4.0% | 8.5x → 8.0x |
| Obsidian Vale EDT 5 oz | $148.00 | $124.99 | -15.5% | +4.0% | 10.4x → 8.8x |
| Atlas Meridian EDP 0.66 oz | $48.00 | $39.99 | -16.7% | +3.6% | 4.0x → 3.3x |
| Atlas Meridian EDP 1.7 oz | $99.00 | $95.99 | -3.0% | +4.1% | 7.1x → 6.9x |
| Atlas Meridian EDP 3.4 oz | $125.00 | $130.99 | +4.8% | +3.9% | 7.8x → 8.2x |
| Atlas Meridian EDP 5 oz | $168.00 | $158.99 | -5.4% | +4.3% | 9.6x → 9.1x |
| Ironwood Reverie Elixir 3.4 oz | $152.00 | $160.99 | +5.9% | +4.3% | 6.7x → 7.1x |
| Ironwood Reverie Elixir 5 oz | $180.00 | $186.99 | +3.9% | +3.9% | 6.7x → 6.9x |

## Rationale

**(a) COGS and MSRP.** Current multiples are uneven within the same size (Obsidian 0.66 oz at 3.5x versus 1.7 oz at 8.1x). New prices are set from market price per ounce and checked against COGS. Resulting multiples range from about 3.3x (travel EDP) to 9.1x (jumbo EDP), with gross margins of roughly 70% to 89%.

**(b) Concentration.** Market EDP premiums over EDT run about 13% (travel), 21% (1.7 oz), 26% (3.4 oz), and 27% (5 oz). Company COGS for EDP runs about 20% to 27% above EDT, so the new EDP-over-EDT step tracks both market and cost. Elixir commands a market premium of about 18% to 22% over EDP, but Ironwood COGS sits 42% to 54% above Atlas EDP. Elixir margins are therefore structurally thinner. Matching the EDP margin would require pricing about 20% above market, outside the tolerance band.

**(c) Versus competitors.** Every SKU is within +2.8% to +4.3% of its competitor average. Biggest reductions are on Atlas 0.66 oz, Obsidian 5 oz, and Obsidian 1.7 oz, where current prices are materially above market. Biggest increases are on Ironwood 3.4 oz and Atlas 3.4 oz, which were priced below the premium benchmark.

## Risks and next steps

1. **Verify competitor MSRPs** (Sept 2025, regular price, brand site first, then Sephora, Ulta, or Macy's). Elixir benchmarks have only one to two comps per band and should be treated as directional.
2. **Elixir margin:** Ironwood COGS is the main pressure point. Evaluate cost reduction, a larger-size mix, or a modest elixir premium exception with governance approval.
3. **Obsidian Vale 5 oz (-16%) and Atlas 0.66 oz (-17%)** are the largest moves. Consider phasing or testing in one channel before a full change.
4. **Rebrand timing:** Align new MSRPs with packaging and marketing launch. Re-run the model with the premium adjustment (currently 4%) if leadership wants a stronger or softer premium stance.
</deliverable>