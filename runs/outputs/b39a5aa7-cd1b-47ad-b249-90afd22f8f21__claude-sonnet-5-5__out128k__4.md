<deliverable name="Orchestra_CBA_Cost_Model.xlsx" type="xlsx">
{"sheets":[
{"name":"Summary","rows":[
["Pay type - current calendar year (Year 1)","Q1","Q2","Q3","Q4","Full year","% of pre-tax comp"],
["Minimum Weekly Scale (MWS)","=Projections!B2","=Projections!C2","=Projections!D2","=Projections!E2","=Projections!F2","=F2/F$7"],
["Overscale (net of principal pay where roster shows a total)","=Projections!B3","=Projections!C3","=Projections!D3","=Projections!E3","=Projections!F3","=F3/F$7"],
["Titled Positions / Principal Pay","=Projections!B4","=Projections!C4","=Projections!D4","=Projections!E4","=Projections!F4","=F4/F$7"],
["Media Exploitation Fee","=Projections!B5","=Projections!C5","=Projections!D5","=Projections!E5","=Projections!F5","=F5/F$7"],
["Seniority Pay","=Projections!B6","=Projections!C6","=Projections!D6","=Projections!E6","=Projections!F6","=F6/F$7"],
["Total compensation (pre-tax)","=SUM(B2:B6)","=SUM(C2:C6)","=SUM(D2:D6)","=SUM(E2:E6)","=SUM(F2:F6)","=SUM(G2:G6)"],
["Payroll tax (employer)","=Projections!B8","=Projections!C8","=Projections!D8","=Projections!E8","=Projections!F8",""],
["Total cost of musicians under CBA","=B7+B8","=C7+C8","=D7+D8","=E7+E8","=F7+F8",""],
["","","","","","",""],
["Memo: musicians modeled","=Projections!B11","=Projections!C11","=Projections!D11","=Projections!E11","=Projections!E11",""],
["Memo: average annual total cost per musician","","","","","=F9/F11",""],
["Memo: effective payroll tax rate on comp","=B8/B7","=C8/C7","=D8/D7","=E8/E7","=F8/F7",""],
["Check: per-employee annual wages (Calc_Y1) less summary comp (should be 0)","","","","","=ROUND(SUM(Calc_Y1!F2:F104)*Inputs!C18-F7,2)",""],
["","","","","","",""],
["Key assumptions and notes","","","","","",""],
["1. All drivers are on the Inputs tab (Year 1 = current year, Years 2-3 = projections). Calculations are on Calc_Y1/Y2/Y3 (per musician) and Projections (by type and quarter). Projections shows Y/Y growth.","","","","","",""],
["2. Paid weeks = 52 per year, 13 per quarter (not stated in source; change on Inputs). Media fee is paid for 39 consecutive weeks from the start of the year (all of Q1-Q3, none of Q4).","","","","","",""],
["3. Roster rows flagged 'Reflects total including Principal Pay' (overscale shown includes title pay): title pay is carved out so it is not double counted; net overscale = listed amount less Y1 title pay. Other titled musicians receive title pay in addition to overscale.","","","","","",""],
["4. Seniority is based on completed years of service at the start of the season; in Years 2-3 each musician ages one year per year, so tier moves are captured automatically. Tiers: 5-9 $50, 10-14 $60, 15-19 $70, 20-24 $80, 25+ $90 per week.","","","","","",""],
["5. Missing roster data: Emp #35 (years blank) and Emp #65 (all blank) are assumed 0 years / no overscale / no title; they still receive MWS and the media fee. Emp #103 overscale 0 treated as none. Confirm with HR.","","","","","",""],
["6. Payroll tax is computed per musician on cumulative year-to-date wages: 14.65% on first $7,000, 7.65% from $7,000 to $119,741, 1.45% above. Quarterly tax = change in cumulative tax, so tax falls in later quarters as musicians pass the limit. All CBA pay is treated as taxable wages; no benefits, pension or other employer costs are included (none were provided).","","","","","",""],
["7. Illustrative projection defaults (replace with negotiated terms): MWS +3% per year, overscale +2% per year, all other rates flat, headcount 100% of roster.","","","","","",""]
]},
{"name":"Inputs","rows":[
["Driver","Type","Year 1 (current)","Year 2","Year 3","Notes","Title list (lookup)"],
["Calendar year","Input",2025,"=C2+1","=D2+1","Assumed current calendar year",""],
["Minimum Weekly Scale (MWS) $/week","Input Y1; calc Y2-3",2395,"=C3*(1+D4)","=D3*(1+E4)","Overwrite D3/E3 to hard-code a negotiated scale",""],
["MWS Y/Y increase %","Input","",0.03,0.03,"Illustrative - replace with negotiated increase",""],
["Principal pay % of MWS","Input",0.2,0.2,0.2,"",  "Principal"],
["Associate Principal pay % of MWS","Input",0.1,0.1,0.1,"","Associate Principal"],
["Assistant Principal pay % of MWS","Input",0.1,0.1,0.1,"","Assistant Principal"],
["Media Exploitation Fee $/week","Input",30,30,30,"",""],
["Media fee weeks (consecutive from start of year)","Input",39,39,39,"",""],
["Paid weeks per year","Input",52,52,52,"Assumption - not given in source",""],
["Weeks in Q1","Input",13,13,13,"",""],
["Weeks in Q2","Input",13,13,13,"",""],
["Weeks in Q3","Input",13,13,13,"",""],
["Weeks in Q4","Calc","=C10-SUM(C11:C13)","=D10-SUM(D11:D13)","=E10-SUM(E11:E13)","Balance of paid weeks",""],
["Overscale Y/Y escalator % (net overscale)","Input","",0.02,0.02,"Illustrative - applies to net overscale only",""],
["Overscale index vs Year 1","Calc",1,"=C16*(1+D15)","=D16*(1+E15)","",""],
["Service years added to roster (aging)","Calc",0,"=C17+1","=D17+1","Each musician ages 1 year per year",""],
["Headcount factor (% of roster employed)","Input",1,1,1,"Scales all pay and tax; use for vacancies/additions",""],
["Seniority tier 1 starts (yrs)","Input",5,5,5,"",""],
["Seniority tier 2 starts (yrs)","Input",10,10,10,"",""],
["Seniority tier 3 starts (yrs)","Input",15,15,15,"",""],
["Seniority tier 4 starts (yrs)","Input",20,20,20,"",""],
["Seniority tier 5 starts (yrs)","Input",25,25,25,"",""],
["Seniority tier 1 $/week","Input",50,50,50,"",""],
["Seniority tier 2 $/week","Input",60,60,60,"",""],
["Seniority tier 3 $/week","Input",70,70,70,"",""],
["Seniority tier 4 $/week","Input",80,80,80,"",""],
["Seniority tier 5 $/week","Input",90,90,90,"",""],
["Payroll tax rate - first tier","Input",0.1465,0.1465,0.1465,"",""],
["Payroll tax first tier limit $","Input",7000,7000,7000,"",""],
["Payroll tax rate - second tier","Input",0.0765,0.0765,0.0765,"",""],
["FICA withholding limit $","Input",119741,119741,119741,"Update annually",""],
["Payroll tax rate - above limit","Input",0.0145,0.0145,0.0145,"",""],
["Media fee weeks falling in Q1","Calc","=MIN(C9,C11)","=MIN(D9,D11)","=MIN(E9,E11)","",""],
["Media fee weeks falling in Q2","Calc","=MAX(MIN(C9-C11,C12),0)","=MAX(MIN(D9-D11,D12),0)","=MAX(MIN(E9-E11,E12),0)","",""],
["Media fee weeks falling in Q3","Calc","=MAX(MIN(C9-C11-C12,C13),0)","=MAX(MIN(D9-D11-D12,D13),0)","=MAX(MIN(E9-E11-E12,E13),0)","",""],
["Media fee weeks falling in Q4","Calc","=MAX(MIN(C9-C11-C12-C13,C14),0)","=MAX(MIN(D9-D11-D12-D13,D14),0)","=MAX(MIN(E9-E11-E12-E13,E14),0)","",""]
]},
{"name":"Projections","rows":[
["Line item","=\"Q1 \"&Inputs!$C$2","=\"Q2 \"&Inputs!$C$2","=\"Q3 \"&Inputs!$C$2","=\"Q4 \"&Inputs!$C$2","=\"FY \"&Inputs!$C$2","=\"Q1 \"&Inputs!$D$2","=\"Q2 \"&Inputs!$D$2","=\"Q3 \"&Inputs!$D$2","=\"Q4 \"&Inputs!$D$2","=\"FY \"&Inputs!$D$2","=\"Q1 \"&Inputs!$E$2","=\"Q2 \"&Inputs!$E$2","=\"Q3 \"&Inputs!$E$2","=\"Q4 \"&Inputs!$E$2","=\"FY \"&Inputs!$E$2"],
["Minimum Weekly Scale (MWS)",
"=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$2*Inputs!$C$11*Inputs!$C$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$2*Inputs!$C$12*Inputs!$C$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$2*Inputs!$C$13*Inputs!$C$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$2*Inputs!$C$14*Inputs!$C$18","=SUM(B2:E2)",
"=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$2*Inputs!$D$11*Inputs!$D$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$2*Inputs!$D$12*Inputs!$D$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$2*Inputs!$D$13*Inputs!$D$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$2*Inputs!$D$14*Inputs!$D$18","=SUM(G2:J2)",
"=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$2*Inputs!$E$11*Inputs!$E$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$2*Inputs!$E$12*Inputs!$E$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$2*Inputs!$E$13*Inputs!$E$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$2*Inputs!$E$14*Inputs!$E$18","=SUM(L2:O2)"],
["Overscale (net)",
"=SUM(Calc_Y1!$C$2:$C$104)*Inputs!$C$11*Inputs!$C$18","=SUM(Calc_Y1!$C$2:$C$104)*Inputs!$C$12*Inputs!$C$18","=SUM(Calc_Y1!$C$2:$C$104)*Inputs!$C$13*Inputs!$C$18","=SUM(Calc_Y1!$C$2:$C$104)*Inputs!$C$14*Inputs!$C$18","=SUM(B3:E3)",
"=SUM(Calc_Y2!$C$2:$C$104)*Inputs!$D$11*Inputs!$D$18","=SUM(Calc_Y2!$C$2:$C$104)*Inputs!$D$12*Inputs!$D$18","=SUM(Calc_Y2!$C$2:$C$104)*Inputs!$D$13*Inputs!$D$18","=SUM(Calc_Y2!$C$2:$C$104)*Inputs!$D$14*Inputs!$D$18","=SUM(G3:J3)",
"=SUM(Calc_Y3!$C$2:$C$104)*Inputs!$E$11*Inputs!$E$18","=SUM(Calc_Y3!$C$2:$C$104)*Inputs!$E$12*Inputs!$E$18","=SUM(Calc_Y3!$C$2:$C$104)*Inputs!$E$13*Inputs!$E$18","=SUM(Calc_Y3!$C$2:$C$104)*Inputs!$E$14*Inputs!$E$18","=SUM(L3:O3)"],
["Titled Positions / Principal Pay",
"=SUM(Calc_Y1!$B$2:$B$104)*Inputs!$C$11*Inputs!$C$18","=SUM(Calc_Y1!$B$2:$B$104)*Inputs!$C$12*Inputs!$C$18","=SUM(Calc_Y1!$B$2:$B$104)*Inputs!$C$13*Inputs!$C$18","=SUM(Calc_Y1!$B$2:$B$104)*Inputs!$C$14*Inputs!$C$18","=SUM(B4:E4)",
"=SUM(Calc_Y2!$B$2:$B$104)*Inputs!$D$11*Inputs!$D$18","=SUM(Calc_Y2!$B$2:$B$104)*Inputs!$D$12*Inputs!$D$18","=SUM(Calc_Y2!$B$2:$B$104)*Inputs!$D$13*Inputs!$D$18","=SUM(Calc_Y2!$B$2:$B$104)*Inputs!$D$14*Inputs!$D$18","=SUM(G4:J4)",
"=SUM(Calc_Y3!$B$2:$B$104)*Inputs!$E$11*Inputs!$E$18","=SUM(Calc_Y3!$B$2:$B$104)*Inputs!$E$12*Inputs!$E$18","=SUM(Calc_Y3!$B$2:$B$104)*Inputs!$E$13*Inputs!$E$18","=SUM(Calc_Y3!$B$2:$B$104)*Inputs!$E$14*Inputs!$E$18","=SUM(L4:O4)"],
["Media Exploitation Fee",
"=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$5*Inputs!$C$34*Inputs!$C$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$5*Inputs!$C$35*Inputs!$C$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$5*Inputs!$C$36*Inputs!$C$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y1!$J$5*Inputs!$C$37*Inputs!$C$18","=SUM(B5:E5)",
"=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$5*Inputs!$D$34*Inputs!$D$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$5*Inputs!$D$35*Inputs!$D$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$5*Inputs!$D$36*Inputs!$D$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y2!$J$5*Inputs!$D$37*Inputs!$D$18","=SUM(G5:J5)",
"=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$5*Inputs!$E$34*Inputs!$E$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$5*Inputs!$E$35*Inputs!$E$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$5*Inputs!$E$36*Inputs!$E$18","=COUNT(Roster!$A$2:$A$104)*Calc_Y3!$J$5*Inputs!$E$37*Inputs!$E$18","=SUM(L5:O5)"],
["Seniority Pay",
"=SUM(Calc_Y1!$D$2:$D$104)*Inputs!$C$11*Inputs!$C$18","=SUM(Calc_Y1!$D$2:$D$104)*Inputs!$C$12*Inputs!$C$18","=SUM(Calc_Y1!$D$2:$D$104)*Inputs!$C$13*Inputs!$C$18","=SUM(Calc_Y1!$D$2:$D$104)*Inputs!$C$14*Inputs!$C$18","=SUM(B6:E6)",
"=SUM(Calc_Y2!$D$2:$D$104)*Inputs!$D$11*Inputs!$D$18","=SUM(Calc_Y2!$D$2:$D$104)*Inputs!$D$12*Inputs!$D$18","=SUM(Calc_Y2!$D$2:$D$104)*Inputs!$D$13*Inputs!$D$18","=SUM(Calc_Y2!$D$2:$D$104)*Inputs!$D$14*Inputs!$D$18","=SUM(G6:J6)",
"=SUM(Calc_Y3!$D$2:$D$104)*Inputs!$E$11*Inputs!$E$18","=SUM(Calc_Y3!$D$2:$D$104)*Inputs!$E$12*Inputs!$E$18","=SUM(Calc_Y3!$D$2:$D$104)*Inputs!$E$13*Inputs!$E$18","=SUM(Calc_Y3!$D$2:$D$104)*Inputs!$E$14*Inputs!$E$18","=SUM(L6:O6)"],
["Total compensation (pre-tax)","=SUM(B2:B6)","=SUM(C2:C6)","=SUM(D2:D6)","=SUM(E2:E6)","=SUM(F2:F6)","=SUM(G2:G6)","=SUM(H2:H6)","=SUM(I2:I6)","=SUM(J2:J6)","=SUM(K2:K6)","=SUM(L2:L6)","=SUM(M2:M6)","=SUM(N2:N6)","=SUM(O2:O6)","=SUM(P2:P6)"],
["Payroll tax (employer)",
"=Calc_Y1!$J$34*Inputs!$C$18","=(Calc_Y1!$J$35-Calc_Y1!$J$34)*Inputs!$C$18","=(Calc_Y1!$J$36-Calc_Y1!$J$35)*Inputs!$C$18","=(Calc_Y1!$J$37-Calc_Y1!$J$36)*Inputs!$C$18","=SUM(B8:E8)",
"=Calc_Y2!$J$34*Inputs!$D$18","=(Calc_Y2!$J$35-Calc_Y2!$J$34)*Inputs!$D$18","=(Calc_Y2!$J$36-Calc_Y2!$J$35)*Inputs!$D$18","=(Calc_Y2!$J$37-Calc_Y2!$J$36)*Inputs!$D$18","=SUM(G8:J8)",
"=Calc_Y3!$J$34*Inputs!$E$18","=(Calc_Y3!$J$35-Calc_Y3!$J$34)*Inputs!$E$18","=(Calc_Y3!$J$36-Calc_Y3!$J$35)*Inputs!$E$18","=(Calc_Y3!$J$37-Calc_Y3!$J$36)*Inputs!$E$18","=SUM(L8:O8)"],
["Total cost under CBA","=B7+B8","=C7+C8","=D7+D8","=E7+E8","=F7+F8","=G7+G8","=H7+H8","=I7+I8","=J7+J8","=K7+K8","=L7+L8","=M7+M8","=N7+N8","=O7+O8","=P7+P8"],
["","","","","","","","","","","","","","","",""],
["Musicians modeled (roster x headcount factor)","=COUNT(Roster!$A$2:$A$104)*Inputs!$C$18","=B11","=B11","=B11","=B11","=COUNT(Roster!$A$2:$A$104)*Inputs!$D$18","=G11","=G11","=G11","=G11","=COUNT(Roster!$A$2:$A$104)*Inputs!$E$18","=L11","=L11","=L11","=L11"],
["","","","","","","","","","","","","","","",""],
["Y/Y growth % (vs same period of prior year)","","","","","","","","","","","","","","",""],
["Minimum Weekly Scale (MWS)","n/a","n/a","n/a","n/a","n/a","=IFERROR(G2/B2-1,0)","=IFERROR(H2/C2-1,0)","=IFERROR(I2/D2-1,0)","=IFERROR(J2/E2-1,0)","=IFERROR(K2/F2-1,0)","=IFERROR(L2/G2-1,0)","=IFERROR(M2/H2-1,0)","=IFERROR(N2/I2-1,0)","=IFERROR(O2/J2-1,0)","=IFERROR(P2/K2-1,0)"],
["Overscale (net)","n/a","n/a","n/a","n/a","n/a","=IFERROR(G3/B3-1,0)","=IFERROR(H3/C3-1,0)","=IFERROR(I3/D3-1,0)","=IFERROR(J3/E3-1,0)","=IFERROR(K3/F3-1,0)","=IFERROR(L3/G3-1,0)","=IFERROR(M3/H3-1,0)","=IFERROR(N3/I3-1,0)","=IFERROR(O3/J3-1,0)","=IFERROR(P3/K3-1,0)"],
["Titled Positions / Principal Pay","n/a","n/a","n/a","n/a","n/a","=IFERROR(G4/B4-1,0)","=IFERROR(H4/C4-1,0)","=IFERROR(I4/D4-1,0)","=IFERROR(J4/E4-1,0)","=IFERROR(K4/F4-1,0)","=IFERROR(L4/G4-1,0)","=IFERROR(M4/H4-1,0)","=IFERROR(N4/I4-1,0)","=IFERROR(O4/J4-1,0)","=IFERROR(P4/K4-1,0)"],
["Media Exploitation Fee","n/a","n/a","n/a","n/a","n/a","=IFERROR(G5/B5-1,0)","=IFERROR(H5/C5-1,0)","=IFERROR(I5/D5-1,0)","=IFERROR(J5/E5-1,0)","=IFERROR(K5/F5-1,0)","=IFERROR(L5/G5-1,0)","=IFERROR(M5/H5-1,0)","=IFERROR(N5/I5-1,0)","=IFERROR(O5/J5-1,0)","=IFERROR(P5/K5-1,0)"],
["Seniority Pay","n/a","n/a","n/a","n/a","n/a","=IFERROR(G6/B6-1,0)","=IFERROR(H6/C6-1,0)","=IFERROR(I6/D6-1,0)","=IFERROR(J6/E6-1,0)","=IFERROR(K6/F6-1,0)","=IFERROR(L6/G6-1,0)","=IFERROR(M6/H6-1,0)","=IFERROR(N6/I6-1,0)","=IFERROR(O6/J6-1,0)","=IFERROR(P6/K6-1,0)"],
["Total compensation (pre-tax)","n/a","n/a","n/a","n/a","n/a","=IFERROR(G7/B7-1,0)","=IFERROR(H7/C7-1,0)","=IFERROR(I7/D7-1,0)","=IFERROR(J7/E7-1,0)","=IFERROR(K7/F7-1,0)","=IFERROR(L7/G7-1,0)","=IFERROR(M7/H7-1,0)","=IFERROR(N7/I7-1,0)","=IFERROR(O7/J7-1,0)","=IFERROR(P7/K7-1,0)"],
["Payroll tax (employer)","n/a","n/a","n/a","n/a","n/a","=IFERROR(G8/B8-1,0)","=IFERROR(H8/C8-1,0)","=IFERROR(I8/D8-1,0)","=IFERROR(J8/E8-1,0)","=IFERROR(K8/F8-1,0)","=IFERROR(L8/G8-1,0)","=IFERROR(M8/H8-1,0)","=IFERROR(N8/I8-1,0)","=IFERROR(O8/J8-1,0)","=IFERROR(P8/K8-1,0)"],
["Total cost under CBA","n/a","n/a","n/a","n/a","n/a","=IFERROR(G9/B9-1,0)","=IFERROR(H9/C9-1,0)","=IFERROR(I9/D9-1,0)","=IFERROR(J9/E9-1,0)","=IFERROR(K9/F9-1,0)","=IFERROR(L9/G9-1,0)","=IFERROR(M9/H9-1,0)","=IFERROR(N9/I9-1,0)","=IFERROR(O9/J9-1,0)","=IFERROR(P9/K9-1,0)"]
]},
{"name":"Roster","rows":[
["Employee #","Titled Positions","Overscale (as provided)","Years of Service","Notes","Overscale includes title pay? (1=yes)","Years used","Title code (0=none)","Net overscale $/wk (Y1 base)","Data flag"],
[1,"Principal",300,0,"","=IF(ISNUMBER(SEARCH(\"including\",E2)),1,0)","=IF(ISNUMBER(D2),D2,0)","=IFERROR(MATCH(B2,Inputs!$G$5:$G$7,0),0)","=MAX(N(C2)-F2*INDEX(Calc_Y1!$J$14:$J$17,H2+1),0)","=IF(ISNUMBER(D2),\"\",\"Years missing - assumed 0\")"],
[2,"","",8,"","=IF(ISNUMBER(SEARCH(\"including\",E3)),1,0)","=IF(ISNUMBER(D3),D3,0)","=IFERROR(MATCH(B3,Inputs!$G$5:$G$7,0),0)","=MAX(N(C3)-F3*INDEX(Calc_Y1!$J$14:$J$17,H3+1),0)","=IF(ISNUMBER(D3),\"\",\"Years missing - assumed 0\")"],
[3,"Principal",500,12,"","=IF(ISNUMBER(SEARCH(\"including\",E4)),1,0)","=IF(ISNUMBER(D4),D4,0)","=IFERROR(MATCH(B4,Inputs!$G$5:$G$7,0),0)","=MAX(N(C4)-F4*INDEX(Calc_Y1!$J$14:$J$17,H4+1),0)","=IF(ISNUMBER(D4),\"\",\"Years missing - assumed 0\")"],
[4,"",50,36,"","=IF(ISNUMBER(SEARCH(\"including\",E5)),1,0)","=IF(ISNUMBER(D5),D5,0)","=IFERROR(MATCH(B5,Inputs!$G$5:$G$7,0),0)","=MAX(N(C5)-F5*INDEX(Calc_Y1!$J$14:$J$17,H5+1),0)","=IF(ISNUMBER(D5),\"\",\"Years missing - assumed 0\")"],
[5,"Associate Principal",350,24,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E6)),1,0)","=IF(ISNUMBER(D6),D6,0)","=IFERROR(MATCH(B6,Inputs!$G$5:$G$7,0),0)","=MAX(N(C6)-F6*INDEX(Calc_Y1!$J$14:$J$17,H6+1),0)","=IF(ISNUMBER(D6),\"\",\"Years missing - assumed 0\")"],
[6,"Principal",1500,13,"","=IF(ISNUMBER(SEARCH(\"including\",E7)),1,0)","=IF(ISNUMBER(D7),D7,0)","=IFERROR(MATCH(B7,Inputs!$G$5:$G$7,0),0)","=MAX(N(C7)-F7*INDEX(Calc_Y1!$J$14:$J$17,H7+1),0)","=IF(ISNUMBER(D7),\"\",\"Years missing - assumed 0\")"],
[7,"Principal",1400,7,"","=IF(ISNUMBER(SEARCH(\"including\",E8)),1,0)","=IF(ISNUMBER(D8),D8,0)","=IFERROR(MATCH(B8,Inputs!$G$5:$G$7,0),0)","=MAX(N(C8)-F8*INDEX(Calc_Y1!$J$14:$J$17,H8+1),0)","=IF(ISNUMBER(D8),\"\",\"Years missing - assumed 0\")"],
[8,"Principal",700,9,"","=IF(ISNUMBER(SEARCH(\"including\",E9)),1,0)","=IF(ISNUMBER(D9),D9,0)","=IFERROR(MATCH(B9,Inputs!$G$5:$G$7,0),0)","=MAX(N(C9)-F9*INDEX(Calc_Y1!$J$14:$J$17,H9+1),0)","=IF(ISNUMBER(D9),\"\",\"Years missing - assumed 0\")"],
[9,"",40,22,"","=IF(ISNUMBER(SEARCH(\"including\",E10)),1,0)","=IF(ISNUMBER(D10),D10,0)","=IFERROR(MATCH(B10,Inputs!$G$5:$G$7,0),0)","=MAX(N(C10)-F10*INDEX(Calc_Y1!$J$14:$J$17,H10+1),0)","=IF(ISNUMBER(D10),\"\",\"Years missing - assumed 0\")"],
[10,"Associate Principal","",34,"","=IF(ISNUMBER(SEARCH(\"including\",E11)),1,0)","=IF(ISNUMBER(D11),D11,0)","=IFERROR(MATCH(B11,Inputs!$G$5:$G$7,0),0)","=MAX(N(C11)-F11*INDEX(Calc_Y1!$J$14:$J$17,H11+1),0)","=IF(ISNUMBER(D11),\"\",\"Years missing - assumed 0\")"],
[11,"",150,25,"","=IF(ISNUMBER(SEARCH(\"including\",E12)),1,0)","=IF(ISNUMBER(D12),D12,0)","=IFERROR(MATCH(B12,Inputs!$G$5:$G$7,0),0)","=MAX(N(C12)-F12*INDEX(Calc_Y1!$J$14:$J$17,H12+1),0)","=IF(ISNUMBER(D12),\"\",\"Years missing - assumed 0\")"],
[12,"",50,34,"","=IF(ISNUMBER(SEARCH(\"including\",E13)),1,0)","=IF(ISNUMBER(D13),D13,0)","=IFERROR(MATCH(B13,Inputs!$G$5:$G$7,0),0)","=MAX(N(C13)-F13*INDEX(Calc_Y1!$J$14:$J$17,H13+1),0)","=IF(ISNUMBER(D13),\"\",\"Years missing - assumed 0\")"],
[13,"Associate Principal",350,8,"","=IF(ISNUMBER(SEARCH(\"including\",E14)),1,0)","=IF(ISNUMBER(D14),D14,0)","=IFERROR(MATCH(B14,Inputs!$G$5:$G$7,0),0)","=MAX(N(C14)-F14*INDEX(Calc_Y1!$J$14:$J$17,H14+1),0)","=IF(ISNUMBER(D14),\"\",\"Years missing - assumed 0\")"],
[14,"Associate Principal",650,5,"","=IF(ISNUMBER(SEARCH(\"including\",E15)),1,0)","=IF(ISNUMBER(D15),D15,0)","=IFERROR(MATCH(B15,Inputs!$G$5:$G$7,0),0)","=MAX(N(C15)-F15*INDEX(Calc_Y1!$J$14:$J$17,H15+1),0)","=IF(ISNUMBER(D15),\"\",\"Years missing - assumed 0\")"],
[15,"",30,23,"","=IF(ISNUMBER(SEARCH(\"including\",E16)),1,0)","=IF(ISNUMBER(D16),D16,0)","=IFERROR(MATCH(B16,Inputs!$G$5:$G$7,0),0)","=MAX(N(C16)-F16*INDEX(Calc_Y1!$J$14:$J$17,H16+1),0)","=IF(ISNUMBER(D16),\"\",\"Years missing - assumed 0\")"],
[16,"","",5,"","=IF(ISNUMBER(SEARCH(\"including\",E17)),1,0)","=IF(ISNUMBER(D17),D17,0)","=IFERROR(MATCH(B17,Inputs!$G$5:$G$7,0),0)","=MAX(N(C17)-F17*INDEX(Calc_Y1!$J$14:$J$17,H17+1),0)","=IF(ISNUMBER(D17),\"\",\"Years missing - assumed 0\")"],
[17,"",20,12,"","=IF(ISNUMBER(SEARCH(\"including\",E18)),1,0)","=IF(ISNUMBER(D18),D18,0)","=IFERROR(MATCH(B18,Inputs!$G$5:$G$7,0),0)","=MAX(N(C18)-F18*INDEX(Calc_Y1!$J$14:$J$17,H18+1),0)","=IF(ISNUMBER(D18),\"\",\"Years missing - assumed 0\")"],
[18,"","",12,"","=IF(ISNUMBER(SEARCH(\"including\",E19)),1,0)","=IF(ISNUMBER(D19),D19,0)","=IFERROR(MATCH(B19,Inputs!$G$5:$G$7,0),0)","=MAX(N(C19)-F19*INDEX(Calc_Y1!$J$14:$J$17,H19+1),0)","=IF(ISNUMBER(D19),\"\",\"Years missing - assumed 0\")"],
[19,"",60,0,"","=IF(ISNUMBER(SEARCH(\"including\",E20)),1,0)","=IF(ISNUMBER(D20),D20,0)","=IFERROR(MATCH(B20,Inputs!$G$5:$G$7,0),0)","=MAX(N(C20)-F20*INDEX(Calc_Y1!$J$14:$J$17,H20+1),0)","=IF(ISNUMBER(D20),\"\",\"Years missing - assumed 0\")"],
[20,"Associate Principal",300,30,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E21)),1,0)","=IF(ISNUMBER(D21),D21,0)","=IFERROR(MATCH(B21,Inputs!$G$5:$G$7,0),0)","=MAX(N(C21)-F21*INDEX(Calc_Y1!$J$14:$J$17,H21+1),0)","=IF(ISNUMBER(D21),\"\",\"Years missing - assumed 0\")"],
[21,"",40,32,"","=IF(ISNUMBER(SEARCH(\"including\",E22)),1,0)","=IF(ISNUMBER(D22),D22,0)","=IFERROR(MATCH(B22,Inputs!$G$5:$G$7,0),0)","=MAX(N(C22)-F22*INDEX(Calc_Y1!$J$14:$J$17,H22+1),0)","=IF(ISNUMBER(D22),\"\",\"Years missing - assumed 0\")"],
[22,"Principal",800,6,"","=IF(ISNUMBER(SEARCH(\"including\",E23)),1,0)","=IF(ISNUMBER(D23),D23,0)","=IFERROR(MATCH(B23,Inputs!$G$5:$G$7,0),0)","=MAX(N(C23)-F23*INDEX(Calc_Y1!$J$14:$J$17,H23+1),0)","=IF(ISNUMBER(D23),\"\",\"Years missing - assumed 0\")"],
[23,"",400,7,"","=IF(ISNUMBER(SEARCH(\"including\",E24)),1,0)","=IF(ISNUMBER(D24),D24,0)","=IFERROR(MATCH(B24,Inputs!$G$5:$G$7,0),0)","=MAX(N(C24)-F24*INDEX(Calc_Y1!$J$14:$J$17,H24+1),0)","=IF(ISNUMBER(D24),\"\",\"Years missing - assumed 0\")"],
[24,"Assistant Principal","",32,"","=IF(ISNUMBER(SEARCH(\"including\",E25)),1,0)","=IF(ISNUMBER(D25),D25,0)","=IFERROR(MATCH(B25,Inputs!$G$5:$G$7,0),0)","=MAX(N(C25)-F25*INDEX(Calc_Y1!$J$14:$J$17,H25+1),0)","=IF(ISNUMBER(D25),\"\",\"Years missing - assumed 0\")"],
[25,"",20,13,"","=IF(ISNUMBER(SEARCH(\"including\",E26)),1,0)","=IF(ISNUMBER(D26),D26,0)","=IFERROR(MATCH(B26,Inputs!$G$5:$G$7,0),0)","=MAX(N(C26)-F26*INDEX(Calc_Y1!$J$14:$J$17,H26+1),0)","=IF(ISNUMBER(D26),\"\",\"Years missing - assumed 0\")"],
[26,"",60,39,"","=IF(ISNUMBER(SEARCH(\"including\",E27)),1,0)","=IF(ISNUMBER(D27),D27,0)","=IFERROR(MATCH(B27,Inputs!$G$5:$G$7,0),0)","=MAX(N(C27)-F27*INDEX(Calc_Y1!$J$14:$J$17,H27+1),0)","=IF(ISNUMBER(D27),\"\",\"Years missing - assumed 0\")"],
[27,"Assistant Principal","",0,"","=IF(ISNUMBER(SEARCH(\"including\",E28)),1,0)","=IF(ISNUMBER(D28),D28,0)","=IFERROR(MATCH(B28,Inputs!$G$5:$G$7,0),0)","=MAX(N(C28)-F28*INDEX(Calc_Y1!$J$14:$J$17,H28+1),0)","=IF(ISNUMBER(D28),\"\",\"Years missing - assumed 0\")"],
[28,"",240,33,"","=IF(ISNUMBER(SEARCH(\"including\",E29)),1,0)","=IF(ISNUMBER(D29),D29,0)","=IFERROR(MATCH(B29,Inputs!$G$5:$G$7,0),0)","=MAX(N(C29)-F29*INDEX(Calc_Y1!$J$14:$J$17,H29+1),0)","=IF(ISNUMBER(D29),\"\",\"Years missing - assumed 0\")"],
[29,"Assistant Principal","",39,"","=IF(ISNUMBER(SEARCH(\"including\",E30)),1,0)","=IF(ISNUMBER(D30),D30,0)","=IFERROR(MATCH(B30,Inputs!$G$5:$G$7,0),0)","=MAX(N(C30)-F30*INDEX(Calc_Y1!$J$14:$J$17,H30+1),0)","=IF(ISNUMBER(D30),\"\",\"Years missing - assumed 0\")"],
[30,"",60,22,"","=IF(ISNUMBER(SEARCH(\"including\",E31)),1,0)","=IF(ISNUMBER(D31),D31,0)","=IFERROR(MATCH(B31,Inputs!$G$5:$G$7,0),0)","=MAX(N(C31)-F31*INDEX(Calc_Y1!$J$14:$J$17,H31+1),0)","=IF(ISNUMBER(D31),\"\",\"Years missing - assumed 0\")"],
[31,"Associate Principal",775,2,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E32)),1,0)","=IF(ISNUMBER(D32),D32,0)","=IFERROR(MATCH(B32,Inputs!$G$5:$G$7,0),0)","=MAX(N(C32)-F32*INDEX(Calc_Y1!$J$14:$J$17,H32+1),0)","=IF(ISNUMBER(D32),\"\",\"Years missing - assumed 0\")"],
[32,"",90,23,"","=IF(ISNUMBER(SEARCH(\"including\",E33)),1,0)","=IF(ISNUMBER(D33),D33,0)","=IFERROR(MATCH(B33,Inputs!$G$5:$G$7,0),0)","=MAX(N(C33)-F33*INDEX(Calc_Y1!$J$14:$J$17,H33+1),0)","=IF(ISNUMBER(D33),\"\",\"Years missing - assumed 0\")"],
[33,"",60,32,"","=IF(ISNUMBER(SEARCH(\"including\",E34)),1,0)","=IF(ISNUMBER(D34),D34,0)","=IFERROR(MATCH(B34,Inputs!$G$5:$G$7,0),0)","=MAX(N(C34)-F34*INDEX(Calc_Y1!$J$14:$J$17,H34+1),0)","=IF(ISNUMBER(D34),\"\",\"Years missing - assumed 0\")"],
[34,"",40,36,"","=IF(ISNUMBER(SEARCH(\"including\",E35)),1,0)","=IF(ISNUMBER(D35),D35,0)","=IFERROR(MATCH(B35,Inputs!$G$5:$G$7,0),0)","=MAX(N(C35)-F35*INDEX(Calc_Y1!$J$14:$J$17,H35+1),0)","=IF(ISNUMBER(D35),\"\",\"Years missing - assumed 0\")"],
[35,"",30,"","","=IF(ISNUMBER(SEARCH(\"including\",E36)),1,0)","=IF(ISNUMBER(D36),D36,0)","=IFERROR(MATCH(B36,Inputs!$G$5:$G$7,0),0)","=MAX(N(C36)-F36*INDEX(Calc_Y1!$J$14:$J$17,H36+1),0)","=IF(ISNUMBER(D36),\"\",\"Years missing - assumed 0\")"],
[36,"",50,36,"","=IF(ISNUMBER(SEARCH(\"including\",E37)),1,0)","=IF(ISNUMBER(D37),D37,0)","=IFERROR(MATCH(B37,Inputs!$G$5:$G$7,0),0)","=MAX(N(C37)-F37*INDEX(Calc_Y1!$J$14:$J$17,H37+1),0)","=IF(ISNUMBER(D37),\"\",\"Years missing - assumed 0\")"],
[37,"",300,32,"","=IF(ISNUMBER(SEARCH(\"including\",E38)),1,0)","=IF(ISNUMBER(D38),D38,0)","=IFERROR(MATCH(B38,Inputs!$G$5:$G$7,0),0)","=MAX(N(C38)-F38*INDEX(Calc_Y1!$J$14:$J$17,H38+1),0)","=IF(ISNUMBER(D38),\"\",\"Years missing - assumed 0\")"],
[38,"Principal",700,37,"","=IF(ISNUMBER(SEARCH(\"including\",E39)),1,0)","=IF(ISNUMBER(D39),D39,0)","=IFERROR(MATCH(B39,Inputs!$G$5:$G$7,0),0)","=MAX(N(C39)-F39*INDEX(Calc_Y1!$J$14:$J$17,H39+1),0)","=IF(ISNUMBER(D39),\"\",\"Years missing - assumed 0\")"],
[39,"",70,41,"","=IF(ISNUMBER(SEARCH(\"including\",E40)),1,0)","=IF(ISNUMBER(D40),D40,0)","=IFERROR(MATCH(B40,Inputs!$G$5:$G$7,0),0)","=MAX(N(C40)-F40*INDEX(Calc_Y1!$J$14:$J$17,H40+1),0)","=IF(ISNUMBER(D40),\"\",\"Years missing - assumed 0\")"],
[40,"",94,40,"","=IF(ISNUMBER(SEARCH(\"including\",E41)),1,0)","=IF(ISNUMBER(D41),D41,0)","=IFERROR(MATCH(B41,Inputs!$G$5:$G$7,0),0)","=MAX(N(C41)-F41*INDEX(Calc_Y1!$J$14:$J$17,H41+1),0)","=IF(ISNUMBER(D41),\"\",\"Years missing - assumed 0\")"],
[41,"Principal",600,1,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E42)),1,0)","=IF(ISNUMBER(D42),D42,0)","=IFERROR(MATCH(B42,Inputs!$G$5:$G$7,0),0)","=MAX(N(C42)-F42*INDEX(Calc_Y1!$J$14:$J$17,H42+1),0)","=IF(ISNUMBER(D42),\"\",\"Years missing - assumed 0\")"],
[42,"Principal",1500,6,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E43)),1,0)","=IF(ISNUMBER(D43),D43,0)","=IFERROR(MATCH(B43,Inputs!$G$5:$G$7,0),0)","=MAX(N(C43)-F43*INDEX(Calc_Y1!$J$14:$J$17,H43+1),0)","=IF(ISNUMBER(D43),\"\",\"Years missing - assumed 0\")"],
[43,"",20,9,"","=IF(ISNUMBER(SEARCH(\"including\",E44)),1,0)","=IF(ISNUMBER(D44),D44,0)","=IFERROR(MATCH(B44,Inputs!$G$5:$G$7,0),0)","=MAX(N(C44)-F44*INDEX(Calc_Y1!$J$14:$J$17,H44+1),0)","=IF(ISNUMBER(D44),\"\",\"Years missing - assumed 0\")"],
[44,"",35,16,"","=IF(ISNUMBER(SEARCH(\"including\",E45)),1,0)","=IF(ISNUMBER(D45),D45,0)","=IFERROR(MATCH(B45,Inputs!$G$5:$G$7,0),0)","=MAX(N(C45)-F45*INDEX(Calc_Y1!$J$14:$J$17,H45+1),0)","=IF(ISNUMBER(D45),\"\",\"Years missing - assumed 0\")"],
[45,"Principal",1500,15,"","=IF(ISNUMBER(SEARCH(\"including\",E46)),1,0)","=IF(ISNUMBER(D46),D46,0)","=IFERROR(MATCH(B46,Inputs!$G$5:$G$7,0),0)","=MAX(N(C46)-F46*INDEX(Calc_Y1!$J$14:$J$17,H46+1),0)","=IF(ISNUMBER(D46),\"\",\"Years missing - assumed 0\")"],
[46,"",20,3,"","=IF(ISNUMBER(SEARCH(\"including\",E47)),1,0)","=IF(ISNUMBER(D47),D47,0)","=IFERROR(MATCH(B47,Inputs!$G$5:$G$7,0),0)","=MAX(N(C47)-F47*INDEX(Calc_Y1!$J$14:$J$17,H47+1),0)","=IF(ISNUMBER(D47),\"\",\"Years missing - assumed 0\")"],
[47,"Assistant Principal","",6,"","=IF(ISNUMBER(SEARCH(\"including\",E48)),1,0)","=IF(ISNUMBER(D48),D48,0)","=IFERROR(MATCH(B48,Inputs!$G$5:$G$7,0),0)","=MAX(N(C48)-F48*INDEX(Calc_Y1!$J$14:$J$17,H48+1),0)","=IF(ISNUMBER(D48),\"\",\"Years missing - assumed 0\")"],
[48,"Principal","",44,"","=IF(ISNUMBER(SEARCH(\"including\",E49)),1,0)","=IF(ISNUMBER(D49),D49,0)","=IFERROR(MATCH(B49,Inputs!$G$5:$G$7,0),0)","=MAX(N(C49)-F49*INDEX(Calc_Y1!$J$14:$J$17,H49+1),0)","=IF(ISNUMBER(D49),\"\",\"Years missing - assumed 0\")"],
[49,"",30,5,"","=IF(ISNUMBER(SEARCH(\"including\",E50)),1,0)","=IF(ISNUMBER(D50),D50,0)","=IFERROR(MATCH(B50,Inputs!$G$5:$G$7,0),0)","=MAX(N(C50)-F50*INDEX(Calc_Y1!$J$14:$J$17,H50+1),0)","=IF(ISNUMBER(D50),\"\",\"Years missing - assumed 0\")"],
[50,"",20,38,"","=IF(ISNUMBER(SEARCH(\"including\",E51)),1,0)","=IF(ISNUMBER(D51),D51,0)","=IFERROR(MATCH(B51,Inputs!$G$5:$G$7,0),0)","=MAX(N(C51)-F51*INDEX(Calc_Y1!$J$14:$J$17,H51+1),0)","=IF(ISNUMBER(D51),\"\",\"Years missing - assumed 0\")"],
[51,"",40,18,"","=IF(ISNUMBER(SEARCH(\"including\",E52)),1,0)","=IF(ISNUMBER(D52),D52,0)","=IFERROR(MATCH(B52,Inputs!$G$5:$G$7,0),0)","=MAX(N(C52)-F52*INDEX(Calc_Y1!$J$14:$J$17,H52+1),0)","=IF(ISNUMBER(D52),\"\",\"Years missing - assumed 0\")"],
[52,"",90,16,"","=IF(ISNUMBER(SEARCH(\"including\",E53)),1,0)","=IF(ISNUMBER(D53),D53,0)","=IFERROR(MATCH(B53,Inputs!$G$5:$G$7,0),0)","=MAX(N(C53)-F53*INDEX(Calc_Y1!$J$14:$J$17,H53+1),0)","=IF(ISNUMBER(D53),\"\",\"Years missing - assumed 0\")"],
[53,"",60,21,"","=IF(ISNUMBER(SEARCH(\"including\",E54)),1,0)","=IF(ISNUMBER(D54),D54,0)","=IFERROR(MATCH(B54,Inputs!$G$5:$G$7,0),0)","=MAX(N(C54)-F54*INDEX(Calc_Y1!$J$14:$J$17,H54+1),0)","=IF(ISNUMBER(D54),\"\",\"Years missing - assumed 0\")"],
[54,"",35,24,"","=IF(ISNUMBER(SEARCH(\"including\",E55)),1,0)","=IF(ISNUMBER(D55),D55,0)","=IFERROR(MATCH(B55,Inputs!$G$5:$G$7,0),0)","=MAX(N(C55)-F55*INDEX(Calc_Y1!$J$14:$J$17,H55+1),0)","=IF(ISNUMBER(D55),\"\",\"Years missing - assumed 0\")"],
[55,"",40,25,"","=IF(ISNUMBER(SEARCH(\"including\",E56)),1,0)","=IF(ISNUMBER(D56),D56,0)","=IFERROR(MATCH(B56,Inputs!$G$5:$G$7,0),0)","=MAX(N(C56)-F56*INDEX(Calc_Y1!$J$14:$J$17,H56+1),0)","=IF(ISNUMBER(D56),\"\",\"Years missing - assumed 0\")"],
[56,"Associate Principal",400,21,"","=IF(ISNUMBER(SEARCH(\"including\",E57)),1,0)","=IF(ISNUMBER(D57),D57,0)","=IFERROR(MATCH(B57,Inputs!$G$5:$G$7,0),0)","=MAX(N(C57)-F57*INDEX(Calc_Y1!$J$14:$J$17,H57+1),0)","=IF(ISNUMBER(D57),\"\",\"Years missing - assumed 0\")"],
[57,"",75,24,"","=IF(ISNUMBER(SEARCH(\"including\",E58)),1,0)","=IF(ISNUMBER(D58),D58,0)","=IFERROR(MATCH(B58,Inputs!$G$5:$G$7,0),0)","=MAX(N(C58)-F58*INDEX(Calc_Y1!$J$14:$J$17,H58+1),0)","=IF(ISNUMBER(D58),\"\",\"Years missing - assumed 0\")"],
[58,"",20,11,"","=IF(ISNUMBER(SEARCH(\"including\",E59)),1,0)","=IF(ISNUMBER(D59),D59,0)","=IFERROR(MATCH(B59,Inputs!$G$5:$G$7,0),0)","=MAX(N(C59)-F59*INDEX(Calc_Y1!$J$14:$J$17,H59+1),0)","=IF(ISNUMBER(D59),\"\",\"Years missing - assumed 0\")"],
[59,"",40,33,"","=IF(ISNUMBER(SEARCH(\"including\",E60)),1,0)","=IF(ISNUMBER(D60),D60,0)","=IFERROR(MATCH(B60,Inputs!$G$5:$G$7,0),0)","=MAX(N(C60)-F60*INDEX(Calc_Y1!$J$14:$J$17,H60+1),0)","=IF(ISNUMBER(D60),\"\",\"Years missing - assumed 0\")"],
[60,"",50,33,"","=IF(ISNUMBER(SEARCH(\"including\",E61)),1,0)","=IF(ISNUMBER(D61),D61,0)","=IFERROR(MATCH(B61,Inputs!$G$5:$G$7,0),0)","=MAX(N(C61)-F61*INDEX(Calc_Y1!$J$14:$J$17,H61+1),0)","=IF(ISNUMBER(D61),\"\",\"Years missing - assumed 0\")"],
[61,"Associate Principal",450,30,"","=IF(ISNUMBER(SEARCH(\"including\",E62)),1,0)","=IF(ISNUMBER(D62),D62,0)","=IFERROR(MATCH(B62,Inputs!$G$5:$G$7,0),0)","=MAX(N(C62)-F62*INDEX(Calc_Y1!$J$14:$J$17,H62+1),0)","=IF(ISNUMBER(D62),\"\",\"Years missing - assumed 0\")"],
[62,"",50,25,"","=IF(ISNUMBER(SEARCH(\"including\",E63)),1,0)","=IF(ISNUMBER(D63),D63,0)","=IFERROR(MATCH(B63,Inputs!$G$5:$G$7,0),0)","=MAX(N(C63)-F63*INDEX(Calc_Y1!$J$14:$J$17,H63+1),0)","=IF(ISNUMBER(D63),\"\",\"Years missing - assumed 0\")"],
[63,"",80,27,"","=IF(ISNUMBER(SEARCH(\"including\",E64)),1,0)","=IF(ISNUMBER(D64),D64,0)","=IFERROR(MATCH(B64,Inputs!$G$5:$G$7,0),0)","=MAX(N(C64)-F64*INDEX(Calc_Y1!$J$14:$J$17,H64+1),0)","=IF(ISNUMBER(D64),\"\",\"Years missing - assumed 0\")"],
[64,"",50,30,"","=IF(ISNUMBER(SEARCH(\"including\",E65)),1,0)","=IF(ISNUMBER(D65),D65,0)","=IFERROR(MATCH(B65,Inputs!$G$5:$G$7,0),0)","=MAX(N(C65)-F65*INDEX(Calc_Y1!$J$14:$J$17,H65+1),0)","=IF(ISNUMBER(D65),\"\",\"Years missing - assumed 0\")"],
[65,"","","","","=IF(ISNUMBER(SEARCH(\"including\",E66)),1,0)","=IF(ISNUMBER(D66),D66,0)","=IFERROR(MATCH(B66,Inputs!$G$5:$G$7,0),0)","=MAX(N(C66)-F66*INDEX(Calc_Y1!$J$14:$J$17,H66+1),0)","=IF(ISNUMBER(D66),\"\",\"Years missing - assumed 0\")"],
[66,"",65,17,"","=IF(ISNUMBER(SEARCH(\"including\",E67)),1,0)","=IF(ISNUMBER(D67),D67,0)","=IFERROR(MATCH(B67,Inputs!$G$5:$G$7,0),0)","=MAX(N(C67)-F67*INDEX(Calc_Y1!$J$14:$J$17,H67+1),0)","=IF(ISNUMBER(D67),\"\",\"Years missing - assumed 0\")"],
[67,"",20,16,"","=IF(ISNUMBER(SEARCH(\"including\",E68)),1,0)","=IF(ISNUMBER(D68),D68,0)","=IFERROR(MATCH(B68,Inputs!$G$5:$G$7,0),0)","=MAX(N(C68)-F68*INDEX(Calc_Y1!$J$14:$J$17,H68+1),0)","=IF(ISNUMBER(D68),\"\",\"Years missing - assumed 0\")"],
[68,"Principal",1400,37,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E69)),1,0)","=IF(ISNUMBER(D69),D69,0)","=IFERROR(MATCH(B69,Inputs!$G$5:$G$7,0),0)","=MAX(N(C69)-F69*INDEX(Calc_Y1!$J$14:$J$17,H69+1),0)","=IF(ISNUMBER(D69),\"\",\"Years missing - assumed 0\")"],
[69,"",550,19,"","=IF(ISNUMBER(SEARCH(\"including\",E70)),1,0)","=IF(ISNUMBER(D70),D70,0)","=IFERROR(MATCH(B70,Inputs!$G$5:$G$7,0),0)","=MAX(N(C70)-F70*INDEX(Calc_Y1!$J$14:$J$17,H70+1),0)","=IF(ISNUMBER(D70),\"\",\"Years missing - assumed 0\")"],
[70,"Principal",1300,10,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E71)),1,0)","=IF(ISNUMBER(D71),D71,0)","=IFERROR(MATCH(B71,Inputs!$G$5:$G$7,0),0)","=MAX(N(C71)-F71*INDEX(Calc_Y1!$J$14:$J$17,H71+1),0)","=IF(ISNUMBER(D71),\"\",\"Years missing - assumed 0\")"],
[71,"",50,32,"","=IF(ISNUMBER(SEARCH(\"including\",E72)),1,0)","=IF(ISNUMBER(D72),D72,0)","=IFERROR(MATCH(B72,Inputs!$G$5:$G$7,0),0)","=MAX(N(C72)-F72*INDEX(Calc_Y1!$J$14:$J$17,H72+1),0)","=IF(ISNUMBER(D72),\"\",\"Years missing - assumed 0\")"],
[72,"",150,23,"","=IF(ISNUMBER(SEARCH(\"including\",E73)),1,0)","=IF(ISNUMBER(D73),D73,0)","=IFERROR(MATCH(B73,Inputs!$G$5:$G$7,0),0)","=MAX(N(C73)-F73*INDEX(Calc_Y1!$J$14:$J$17,H73+1),0)","=IF(ISNUMBER(D73),\"\",\"Years missing - assumed 0\")"],
[73,"Principal",600,33,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E74)),1,0)","=IF(ISNUMBER(D74),D74,0)","=IFERROR(MATCH(B74,Inputs!$G$5:$G$7,0),0)","=MAX(N(C74)-F74*INDEX(Calc_Y1!$J$14:$J$17,H74+1),0)","=IF(ISNUMBER(D74),\"\",\"Years missing - assumed 0\")"],
[74,"",75,30,"","=IF(ISNUMBER(SEARCH(\"including\",E75)),1,0)","=IF(ISNUMBER(D75),D75,0)","=IFERROR(MATCH(B75,Inputs!$G$5:$G$7,0),0)","=MAX(N(C75)-F75*INDEX(Calc_Y1!$J$14:$J$17,H75+1),0)","=IF(ISNUMBER(D75),\"\",\"Years missing - assumed 0\")"],
[75,"Associate Principal",350,26,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E76)),1,0)","=IF(ISNUMBER(D76),D76,0)","=IFERROR(MATCH(B76,Inputs!$G$5:$G$7,0),0)","=MAX(N(C76)-F76*INDEX(Calc_Y1!$J$14:$J$17,H76+1),0)","=IF(ISNUMBER(D76),\"\",\"Years missing - assumed 0\")"],
[76,"",60,40,"","=IF(ISNUMBER(SEARCH(\"including\",E77)),1,0)","=IF(ISNUMBER(D77),D77,0)","=IFERROR(MATCH(B77,Inputs!$G$5:$G$7,0),0)","=MAX(N(C77)-F77*INDEX(Calc_Y1!$J$14:$J$17,H77+1),0)","=IF(ISNUMBER(D77),\"\",\"Years missing - assumed 0\")"],
[77,"",50,25,"","=IF(ISNUMBER(SEARCH(\"including\",E78)),1,0)","=IF(ISNUMBER(D78),D78,0)","=IFERROR(MATCH(B78,Inputs!$G$5:$G$7,0),0)","=MAX(N(C78)-F78*INDEX(Calc_Y1!$J$14:$J$17,H78+1),0)","=IF(ISNUMBER(D78),\"\",\"Years missing - assumed 0\")"],
[78,"",75,40,"","=IF(ISNUMBER(SEARCH(\"including\",E79)),1,0)","=IF(ISNUMBER(D79),D79,0)","=IFERROR(MATCH(B79,Inputs!$G$5:$G$7,0),0)","=MAX(N(C79)-F79*INDEX(Calc_Y1!$J$14:$J$17,H79+1),0)","=IF(ISNUMBER(D79),\"\",\"Years missing - assumed 0\")"],
[79,"",20,5,"","=IF(ISNUMBER(SEARCH(\"including\",E80)),1,0)","=IF(ISNUMBER(D80),D80,0)","=IFERROR(MATCH(B80,Inputs!$G$5:$G$7,0),0)","=MAX(N(C80)-F80*INDEX(Calc_Y1!$J$14:$J$17,H80+1),0)","=IF(ISNUMBER(D80),\"\",\"Years missing - assumed 0\")"],
[80,"",60,32,"","=IF(ISNUMBER(SEARCH(\"including\",E81)),1,0)","=IF(ISNUMBER(D81),D81,0)","=IFERROR(MATCH(B81,Inputs!$G$5:$G$7,0),0)","=MAX(N(C81)-F81*INDEX(Calc_Y1!$J$14:$J$17,H81+1),0)","=IF(ISNUMBER(D81),\"\",\"Years missing - assumed 0\")"],
[81,"",400,27,"","=IF(ISNUMBER(SEARCH(\"including\",E82)),1,0)","=IF(ISNUMBER(D82),D82,0)","=IFERROR(MATCH(B82,Inputs!$G$5:$G$7,0),0)","=MAX(N(C82)-F82*INDEX(Calc_Y1!$J$14:$J$17,H82+1),0)","=IF(ISNUMBER(D82),\"\",\"Years missing - assumed 0\")"],
[82,"",100,32,"","=IF(ISNUMBER(SEARCH(\"including\",E83)),1,0)","=IF(ISNUMBER(D83),D83,0)","=IFERROR(MATCH(B83,Inputs!$G$5:$G$7,0),0)","=MAX(N(C83)-F83*INDEX(Calc_Y1!$J$14:$J$17,H83+1),0)","=IF(ISNUMBER(D83),\"\",\"Years missing - assumed 0\")"],
[83,"",125,28,"","=IF(ISNUMBER(SEARCH(\"including\",E84)),1,0)","=IF(ISNUMBER(D84),D84,0)","=IFERROR(MATCH(B84,Inputs!$G$5:$G$7,0),0)","=MAX(N(C84)-F84*INDEX(Calc_Y1!$J$14:$J$17,H84+1),0)","=IF(ISNUMBER(D84),\"\",\"Years missing - assumed 0\")"],
[84,"",60,14,"","=IF(ISNUMBER(SEARCH(\"including\",E85)),1,0)","=IF(ISNUMBER(D85),D85,0)","=IFERROR(MATCH(B85,Inputs!$G$5:$G$7,0),0)","=MAX(N(C85)-F85*INDEX(Calc_Y1!$J$14:$J$17,H85+1),0)","=IF(ISNUMBER(D85),\"\",\"Years missing - assumed 0\")"],
[85,"",204,36,"","=IF(ISNUMBER(SEARCH(\"including\",E86)),1,0)","=IF(ISNUMBER(D86),D86,0)","=IFERROR(MATCH(B86,Inputs!$G$5:$G$7,0),0)","=MAX(N(C86)-F86*INDEX(Calc_Y1!$J$14:$J$17,H86+1),0)","=IF(ISNUMBER(D86),\"\",\"Years missing - assumed 0\")"],
[86,"",75,41,"","=IF(ISNUMBER(SEARCH(\"including\",E87)),1,0)","=IF(ISNUMBER(D87),D87,0)","=IFERROR(MATCH(B87,Inputs!$G$5:$G$7,0),0)","=MAX(N(C87)-F87*INDEX(Calc_Y1!$J$14:$J$17,H87+1),0)","=IF(ISNUMBER(D87),\"\",\"Years missing - assumed 0\")"],
[87,"Principal",1500,34,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E88)),1,0)","=IF(ISNUMBER(D88),D88,0)","=IFERROR(MATCH(B88,Inputs!$G$5:$G$7,0),0)","=MAX(N(C88)-F88*INDEX(Calc_Y1!$J$14:$J$17,H88+1),0)","=IF(ISNUMBER(D88),\"\",\"Years missing - assumed 0\")"],
[88,"Assistant Principal","",34,"","=IF(ISNUMBER(SEARCH(\"including\",E89)),1,0)","=IF(ISNUMBER(D89),D89,0)","=IFERROR(MATCH(B89,Inputs!$G$5:$G$7,0),0)","=MAX(N(C89)-F89*INDEX(Calc_Y1!$J$14:$J$17,H89+1),0)","=IF(ISNUMBER(D89),\"\",\"Years missing - assumed 0\")"],
[89,"",160,5,"","=IF(ISNUMBER(SEARCH(\"including\",E90)),1,0)","=IF(ISNUMBER(D90),D90,0)","=IFERROR(MATCH(B90,Inputs!$G$5:$G$7,0),0)","=MAX(N(C90)-F90*INDEX(Calc_Y1!$J$14:$J$17,H90+1),0)","=IF(ISNUMBER(D90),\"\",\"Years missing - assumed 0\")"],
[90,"",60,34,"","=IF(ISNUMBER(SEARCH(\"including\",E91)),1,0)","=IF(ISNUMBER(D91),D91,0)","=IFERROR(MATCH(B91,Inputs!$G$5:$G$7,0),0)","=MAX(N(C91)-F91*INDEX(Calc_Y1!$J$14:$J$17,H91+1),0)","=IF(ISNUMBER(D91),\"\",\"Years missing - assumed 0\")"],
[91,"Principal",1700,5,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E92)),1,0)","=IF(ISNUMBER(D92),D92,0)","=IFERROR(MATCH(B92,Inputs!$G$5:$G$7,0),0)","=MAX(N(C92)-F92*INDEX(Calc_Y1!$J$14:$J$17,H92+1),0)","=IF(ISNUMBER(D92),\"\",\"Years missing - assumed 0\")"],
[92,"Associate Principal",400,42,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E93)),1,0)","=IF(ISNUMBER(D93),D93,0)","=IFERROR(MATCH(B93,Inputs!$G$5:$G$7,0),0)","=MAX(N(C93)-F93*INDEX(Calc_Y1!$J$14:$J$17,H93+1),0)","=IF(ISNUMBER(D93),\"\",\"Years missing - assumed 0\")"],
[93,"Principal",1400,34,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E94)),1,0)","=IF(ISNUMBER(D94),D94,0)","=IFERROR(MATCH(B94,Inputs!$G$5:$G$7,0),0)","=MAX(N(C94)-F94*INDEX(Calc_Y1!$J$14:$J$17,H94+1),0)","=IF(ISNUMBER(D94),\"\",\"Years missing - assumed 0\")"],
[94,"",110,22,"","=IF(ISNUMBER(SEARCH(\"including\",E95)),1,0)","=IF(ISNUMBER(D95),D95,0)","=IFERROR(MATCH(B95,Inputs!$G$5:$G$7,0),0)","=MAX(N(C95)-F95*INDEX(Calc_Y1!$J$14:$J$17,H95+1),0)","=IF(ISNUMBER(D95),\"\",\"Years missing - assumed 0\")"],
[95,"",200,21,"","=IF(ISNUMBER(SEARCH(\"including\",E96)),1,0)","=IF(ISNUMBER(D96),D96,0)","=IFERROR(MATCH(B96,Inputs!$G$5:$G$7,0),0)","=MAX(N(C96)-F96*INDEX(Calc_Y1!$J$14:$J$17,H96+1),0)","=IF(ISNUMBER(D96),\"\",\"Years missing - assumed 0\")"],
[96,"",120,15,"","=IF(ISNUMBER(SEARCH(\"including\",E97)),1,0)","=IF(ISNUMBER(D97),D97,0)","=IFERROR(MATCH(B97,Inputs!$G$5:$G$7,0),0)","=MAX(N(C97)-F97*INDEX(Calc_Y1!$J$14:$J$17,H97+1),0)","=IF(ISNUMBER(D97),\"\",\"Years missing - assumed 0\")"],
[97,"",75,28,"","=IF(ISNUMBER(SEARCH(\"including\",E98)),1,0)","=IF(ISNUMBER(D98),D98,0)","=IFERROR(MATCH(B98,Inputs!$G$5:$G$7,0),0)","=MAX(N(C98)-F98*INDEX(Calc_Y1!$J$14:$J$17,H98+1),0)","=IF(ISNUMBER(D98),\"\",\"Years missing - assumed 0\")"],
[98,"Principal",800,12,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E99)),1,0)","=IF(ISNUMBER(D99),D99,0)","=IFERROR(MATCH(B99,Inputs!$G$5:$G$7,0),0)","=MAX(N(C99)-F99*INDEX(Calc_Y1!$J$14:$J$17,H99+1),0)","=IF(ISNUMBER(D99),\"\",\"Years missing - assumed 0\")"],
[99,"Associate Principal",753.46,14,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E100)),1,0)","=IF(ISNUMBER(D100),D100,0)","=IFERROR(MATCH(B100,Inputs!$G$5:$G$7,0),0)","=MAX(N(C100)-F100*INDEX(Calc_Y1!$J$14:$J$17,H100+1),0)","=IF(ISNUMBER(D100),\"\",\"Years missing - assumed 0\")"],
[100,"Associate Principal",600,7,"Reflects total including Principal Pay","=IF(ISNUMBER(SEARCH(\"including\",E101)),1,0)","=IF(ISNUMBER(D101),D101,0)","=IFERROR(MATCH(B101,Inputs!$G$5:$G$7,0),0)","=MAX(N(C101)-F101*INDEX(Calc_Y1!$J$14:$J$17,H101+1),0)","=IF(ISNUMBER(D101),\"\",\"Years missing - assumed 0\")"],
[101,"",30,2,"","=IF(ISNUMBER(SEARCH(\"including\",E102)),1,0)","=IF(ISNUMBER(D102),D102,0)","=IFERROR(MATCH(B102,Inputs!$G$5:$G$7,0),0)","=MAX(N(C102)-F102*INDEX(Calc_Y1!$J$14:$J$17,H102+1),0)","=IF(ISNUMBER(D102),\"\",\"Years missing - assumed 0\")"],
[102,"",20,13,"","=IF(ISNUMBER(SEARCH(\"including\",E103)),1,0)","=IF(ISNUMBER(D103),D103,0)","=IFERROR(MATCH(B103,Inputs!$G$5:$G$7,0),0)","=MAX(N(C103)-F103*INDEX(Calc_Y1!$J$14:$J$17,H103+1),0)","=IF(ISNUMBER(D103),\"\",\"Years missing - assumed 0\")"],
[103,"",0,2,"","=IF(ISNUMBER(SEARCH(\"including\",E104)),1,0)","=IF(ISNUMBER(D104),D104,0)","=IFERROR(MATCH(B104,Inputs!$G$5:$G$7,0),0)","=MAX(N(C104)-F104*INDEX(Calc_Y1!$J$14:$J$17,H104+1),0)","=IF(ISNUMBER(D104),\"\",\"Years missing - assumed 0\")"]
]}
]}
</deliverable>

<notes>
The workbook above is incomplete: the three per-musician calculation tabs (Calc_Y1, Calc_Y2, Calc_Y3) did not fit in this response. Summary, Inputs, Projections and Roster are included. The model will not calculate until those three tabs exist, because Projections and Roster already reference them.

Each tab has the same layout. Row 1 holds the headers: Emp #, Title pay $/wk, Net overscale $/wk, Seniority $/wk, Regular weekly pay, Annual wages. Rows 2-104 hold the musicians, in the same row order as Roster. The parameter block is in I1:J37, pulling from Inputs column C (Y1), D (Y2) or E (Y3).

Row template, for row r:
- A: =Roster!Ar
- B: =INDEX($J$14:$J$17,Roster!$Hr+1)
- C: =Roster!$Ir*$J$3
- D: =IFERROR(LOOKUP(Roster!$Gr+$J$4,$J$24:$J$28,$J$29:$J$33),0)
- E: =$J$2+Br+Cr+Dr
- F: =Er*$J$9+$J$5*$J$13

Parameter block, with X = C, D or E:
- J2: =Inputs!X3
- J3: =Inputs!X16
- J4: =Inputs!X17
- J5: =Inputs!X8
- J6: =Inputs!X11
- J7: =J6+Inputs!X12
- J8: =J7+Inputs!X13
- J9: =J8+Inputs!X14
- J10: =MIN(Inputs!X9,J6)
- J11: =MIN(Inputs!X9,J7)
- J12: =MIN(Inputs!X9,J8)
- J13: =MIN(Inputs!X9,J9)
- J14: 0
- J15: =Inputs!X5*J2
- J16: =Inputs!X6*J2
- J17: =Inputs!X7*J2
- J18: 0
- J19: =Inputs!X30
- J20: =Inputs!X32
- J21: =Inputs!X29
- J22: =Inputs!X31-Inputs!X29
- J23: =Inputs!X33-Inputs!X31
- J24:J28: =Inputs!X19 to X23
- J29:J33: =Inputs!X24 to X28
- J34:J37: cumulative payroll tax at the end of Q1-Q4. For quarter n, with x = $E$2:$E$104*cumWeeks+$J$5*cumMediaWeeks, use SUMPRODUCT((x>$J$18)*(x-$J$18))*$J$21+SUMPRODUCT((x>$J$19)*(x-$J$19))*$J$22+SUMPRODUCT((x>$J$20)*(x-$J$20))*$J$23. cumWeeks and cumMediaWeeks are J6/J10, J7/J11, J8/J12 and J9/J13.

Key assumptions:
- Paid weeks are 52 per year, 13 per quarter. The source does not state this.
- Roster rows noted "Reflects total including Principal Pay" have title pay carved out of overscale, so it is not counted twice.
- Roster rows 35 and 65 have missing data and are assumed to have 0 years of service.
- All CBA pay is treated as taxable wages, and payroll tax is computed on cumulative year-to-date wages.
- The Year 2 and Year 3 growth rates are placeholders (MWS +3%, overscale +2%), to be replaced with negotiated terms.
</notes>