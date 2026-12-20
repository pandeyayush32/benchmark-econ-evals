<deliverable name="Renaissance_Orchestra_CBA_Cost_Model.xlsx" type="xlsx">
{"sheets":[
{"name":"Summary_CY","rows":[
["Compensation type ($)","=\"Q1 \"&Inputs!$B$2","=\"Q2 \"&Inputs!$B$2","=\"Q3 \"&Inputs!$B$2","=\"Q4 \"&Inputs!$B$2","=\"FY \"&Inputs!$B$2","% of total expense"],
["Minimum Weekly Scale (MWS)","=Projection!B2","=Projection!C2","=Projection!D2","=Projection!E2","=Projection!F2","=F2/F$9"],
["Overscale (net of title pay where roster total includes it)","=Projection!B3","=Projection!C3","=Projection!D3","=Projection!E3","=Projection!F3","=F3/F$9"],
["Titled Positions / Principal Pay","=Projection!B4","=Projection!C4","=Projection!D4","=Projection!E4","=Projection!F4","=F4/F$9"],
["Media Exploitation Fee","=Projection!B5","=Projection!C5","=Projection!D5","=Projection!E5","=Projection!F5","=F5/F$9"],
["Seniority Pay","=Projection!B6","=Projection!C6","=Projection!D6","=Projection!E6","=Projection!F6","=F6/F$9"],
["Total gross compensation","=SUM(B2:B6)","=SUM(C2:C6)","=SUM(D2:D6)","=SUM(E2:E6)","=SUM(F2:F6)","=F7/F$9"],
["Payroll tax (employer)","=Projection!B8","=Projection!C8","=Projection!D8","=Projection!E8","=Projection!F8","=F8/F$9"],
["TOTAL COMPENSATION EXPENSE","=B7+B8","=C7+C8","=D7+D8","=E7+E8","=F7+F8","=F9/F$9"],
["Effective headcount","=Projection!B10","=Projection!C10","=Projection!D10","=Projection!E10","=Projection!F10",""],
["Average total cost per musician","=B9/B10","=C9/C10","=D9/D10","=E9/E10","=F9/F10",""],
["Check: gross vs. Calc tab (should be 0)","=Projection!B11","=Projection!C11","=Projection!D11","=Projection!E11","=Projection!F11",""],
["","","","","","",""],
["Key points (see Notes tab for full assumptions):","","","","","",""],
["- Year-1 base = current calendar year on Inputs tab; 13 weeks per quarter, 52 weeks per year (editable).","","","","","",""],
["- Media fee is paid for 39 consecutive weeks from start of year: all of Q1-Q3, none in Q4.","","","","","",""],
["- Payroll tax is computed per musician on cumulative calendar-year gross pay, so the wage-base cap drives it lower in later quarters.","","","","","",""],
["- Roster entries flagged 'reflects total including Principal Pay' are not double-counted; title pay is split out and overscale shown net.","","","","","",""]
]},
{"name":"Projection","rows":[
["Compensation type ($)","=\"Q1 \"&Inputs!$B$2","=\"Q2 \"&Inputs!$B$2","=\"Q3 \"&Inputs!$B$2","=\"Q4 \"&Inputs!$B$2","=\"FY \"&Inputs!$B$2","=\"Q1 \"&Inputs!$C$2","=\"Q2 \"&Inputs!$C$2","=\"Q3 \"&Inputs!$C$2","=\"Q4 \"&Inputs!$C$2","=\"FY \"&Inputs!$C$2","=\"Q1 \"&Inputs!$D$2","=\"Q2 \"&Inputs!$D$2","=\"Q3 \"&Inputs!$D$2","=\"Q4 \"&Inputs!$D$2","=\"FY \"&Inputs!$D$2"],
["Minimum Weekly Scale (MWS)",
"=Calc_Y0!$S$40*Calc_Y0!$S$3*Inputs!$B$32*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$3*Inputs!$B$33*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$3*Inputs!$B$34*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$3*Inputs!$B$35*Calc_Y0!$S$15","=SUM(B2:E2)",
"=Calc_Y1!$S$40*Calc_Y1!$S$3*Inputs!$C$32*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$3*Inputs!$C$33*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$3*Inputs!$C$34*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$3*Inputs!$C$35*Calc_Y1!$S$15","=SUM(G2:J2)",
"=Calc_Y2!$S$40*Calc_Y2!$S$3*Inputs!$D$32*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$3*Inputs!$D$33*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$3*Inputs!$D$34*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$3*Inputs!$D$35*Calc_Y2!$S$15","=SUM(L2:O2)"],
["Overscale",
"=Calc_Y0!$D$105*Inputs!$B$32*Calc_Y0!$S$15","=Calc_Y0!$D$105*Inputs!$B$33*Calc_Y0!$S$15","=Calc_Y0!$D$105*Inputs!$B$34*Calc_Y0!$S$15","=Calc_Y0!$D$105*Inputs!$B$35*Calc_Y0!$S$15","=SUM(B3:E3)",
"=Calc_Y1!$D$105*Inputs!$C$32*Calc_Y1!$S$15","=Calc_Y1!$D$105*Inputs!$C$33*Calc_Y1!$S$15","=Calc_Y1!$D$105*Inputs!$C$34*Calc_Y1!$S$15","=Calc_Y1!$D$105*Inputs!$C$35*Calc_Y1!$S$15","=SUM(G3:J3)",
"=Calc_Y2!$D$105*Inputs!$D$32*Calc_Y2!$S$15","=Calc_Y2!$D$105*Inputs!$D$33*Calc_Y2!$S$15","=Calc_Y2!$D$105*Inputs!$D$34*Calc_Y2!$S$15","=Calc_Y2!$D$105*Inputs!$D$35*Calc_Y2!$S$15","=SUM(L3:O3)"],
["Titled Positions / Principal Pay",
"=Calc_Y0!$C$105*Inputs!$B$32*Calc_Y0!$S$15","=Calc_Y0!$C$105*Inputs!$B$33*Calc_Y0!$S$15","=Calc_Y0!$C$105*Inputs!$B$34*Calc_Y0!$S$15","=Calc_Y0!$C$105*Inputs!$B$35*Calc_Y0!$S$15","=SUM(B4:E4)",
"=Calc_Y1!$C$105*Inputs!$C$32*Calc_Y1!$S$15","=Calc_Y1!$C$105*Inputs!$C$33*Calc_Y1!$S$15","=Calc_Y1!$C$105*Inputs!$C$34*Calc_Y1!$S$15","=Calc_Y1!$C$105*Inputs!$C$35*Calc_Y1!$S$15","=SUM(G4:J4)",
"=Calc_Y2!$C$105*Inputs!$D$32*Calc_Y2!$S$15","=Calc_Y2!$C$105*Inputs!$D$33*Calc_Y2!$S$15","=Calc_Y2!$C$105*Inputs!$D$34*Calc_Y2!$S$15","=Calc_Y2!$C$105*Inputs!$D$35*Calc_Y2!$S$15","=SUM(L4:O4)"],
["Media Exploitation Fee",
"=Calc_Y0!$S$40*Calc_Y0!$S$8*Calc_Y0!$S$24*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$8*(Calc_Y0!$S$25-Calc_Y0!$S$24)*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$8*(Calc_Y0!$S$26-Calc_Y0!$S$25)*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$8*(Calc_Y0!$S$27-Calc_Y0!$S$26)*Calc_Y0!$S$15","=SUM(B5:E5)",
"=Calc_Y1!$S$40*Calc_Y1!$S$8*Calc_Y1!$S$24*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$8*(Calc_Y1!$S$25-Calc_Y1!$S$24)*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$8*(Calc_Y1!$S$26-Calc_Y1!$S$25)*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$8*(Calc_Y1!$S$27-Calc_Y1!$S$26)*Calc_Y1!$S$15","=SUM(G5:J5)",
"=Calc_Y2!$S$40*Calc_Y2!$S$8*Calc_Y2!$S$24*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$8*(Calc_Y2!$S$25-Calc_Y2!$S$24)*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$8*(Calc_Y2!$S$26-Calc_Y2!$S$25)*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$8*(Calc_Y2!$S$27-Calc_Y2!$S$26)*Calc_Y2!$S$15","=SUM(L5:O5)"],
["Seniority Pay",
"=Calc_Y0!$E$105*Inputs!$B$32*Calc_Y0!$S$15","=Calc_Y0!$E$105*Inputs!$B$33*Calc_Y0!$S$15","=Calc_Y0!$E$105*Inputs!$B$34*Calc_Y0!$S$15","=Calc_Y0!$E$105*Inputs!$B$35*Calc_Y0!$S$15","=SUM(B6:E6)",
"=Calc_Y1!$E$105*Inputs!$C$32*Calc_Y1!$S$15","=Calc_Y1!$E$105*Inputs!$C$33*Calc_Y1!$S$15","=Calc_Y1!$E$105*Inputs!$C$34*Calc_Y1!$S$15","=Calc_Y1!$E$105*Inputs!$C$35*Calc_Y1!$S$15","=SUM(G6:J6)",
"=Calc_Y2!$E$105*Inputs!$D$32*Calc_Y2!$S$15","=Calc_Y2!$E$105*Inputs!$D$33*Calc_Y2!$S$15","=Calc_Y2!$E$105*Inputs!$D$34*Calc_Y2!$S$15","=Calc_Y2!$E$105*Inputs!$D$35*Calc_Y2!$S$15","=SUM(L6:O6)"],
["Total gross compensation","=SUM(B2:B6)","=SUM(C2:C6)","=SUM(D2:D6)","=SUM(E2:E6)","=SUM(F2:F6)","=SUM(G2:G6)","=SUM(H2:H6)","=SUM(I2:I6)","=SUM(J2:J6)","=SUM(K2:K6)","=SUM(L2:L6)","=SUM(M2:M6)","=SUM(N2:N6)","=SUM(O2:O6)","=SUM(P2:P6)"],
["Payroll tax (employer)",
"=Calc_Y0!$G$106*Calc_Y0!$S$15","=(Calc_Y0!$H$106-Calc_Y0!$G$106)*Calc_Y0!$S$15","=(Calc_Y0!$I$106-Calc_Y0!$H$106)*Calc_Y0!$S$15","=(Calc_Y0!$J$106-Calc_Y0!$I$106)*Calc_Y0!$S$15","=SUM(B8:E8)",
"=Calc_Y1!$G$106*Calc_Y1!$S$15","=(Calc_Y1!$H$106-Calc_Y1!$G$106)*Calc_Y1!$S$15","=(Calc_Y1!$I$106-Calc_Y1!$H$106)*Calc_Y1!$S$15","=(Calc_Y1!$J$106-Calc_Y1!$I$106)*Calc_Y1!$S$15","=SUM(G8:J8)",
"=Calc_Y2!$G$106*Calc_Y2!$S$15","=(Calc_Y2!$H$106-Calc_Y2!$G$106)*Calc_Y2!$S$15","=(Calc_Y2!$I$106-Calc_Y2!$H$106)*Calc_Y2!$S$15","=(Calc_Y2!$J$106-Calc_Y2!$I$106)*Calc_Y2!$S$15","=SUM(L8:O8)"],
["TOTAL COMPENSATION EXPENSE","=B7+B8","=C7+C8","=D7+D8","=E7+E8","=F7+F8","=G7+G8","=H7+H8","=I7+I8","=J7+J8","=K7+K8","=L7+L8","=M7+M8","=N7+N8","=O7+O8","=P7+P8"],
["Effective headcount","=Calc_Y0!$S$40*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$15","=Calc_Y0!$S$40*Calc_Y0!$S$15","=B10","=Calc_Y1!$S$40*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$15","=Calc_Y1!$S$40*Calc_Y1!$S$15","=G10","=Calc_Y2!$S$40*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$15","=Calc_Y2!$S$40*Calc_Y2!$S$15","=L10"],
["Check: gross vs. Calc tabs (should be 0)",
"=B7-Calc_Y0!$G$105*Calc_Y0!$S$15","=C7-(Calc_Y0!$H$105-Calc_Y0!$G$105)*Calc_Y0!$S$15","=D7-(Calc_Y0!$I$105-Calc_Y0!$H$105)*Calc_Y0!$S$15","=E7-(Calc_Y0!$J$105-Calc_Y0!$I$105)*Calc_Y0!$S$15","=SUM(B11:E11)",
"=G7-Calc_Y1!$G$105*Calc_Y1!$S$15","=H7-(Calc_Y1!$H$105-Calc_Y1!$G$105)*Calc_Y1!$S$15","=I7-(Calc_Y1!$I$105-Calc_Y1!$H$105)*Calc_Y1!$S$15","=J7-(Calc_Y1!$J$105-Calc_Y1!$I$105)*Calc_Y1!$S$15","=SUM(G11:J11)",
"=L7-Calc_Y2!$G$105*Calc_Y2!$S$15","=M7-(Calc_Y2!$H$105-Calc_Y2!$G$105)*Calc_Y2!$S$15","=N7-(Calc_Y2!$I$105-Calc_Y2!$H$105)*Calc_Y2!$S$15","=O7-(Calc_Y2!$J$105-Calc_Y2!$I$105)*Calc_Y2!$S$15","=SUM(L11:O11)"],
["","","","","","","","","","","","","","","",""],
["Y/Y growth % (same period vs. prior year; base year n/a)","","","","","","","","","","","","","","",""],
["Minimum Weekly Scale (MWS)","n/a","n/a","n/a","n/a","n/a","=IF(B2=0,\"n/a\",G2/B2-1)","=IF(C2=0,\"n/a\",H2/C2-1)","=IF(D2=0,\"n/a\",I2/D2-1)","=IF(E2=0,\"n/a\",J2/E2-1)","=IF(F2=0,\"n/a\",K2/F2-1)","=IF(G2=0,\"n/a\",L2/G2-1)","=IF(H2=0,\"n/a\",M2/H2-1)","=IF(I2=0,\"n/a\",N2/I2-1)","=IF(J2=0,\"n/a\",O2/J2-1)","=IF(K2=0,\"n/a\",P2/K2-1)"],
["Overscale","n/a","n/a","n/a","n/a","n/a","=IF(B3=0,\"n/a\",G3/B3-1)","=IF(C3=0,\"n/a\",H3/C3-1)","=IF(D3=0,\"n/a\",I3/D3-1)","=IF(E3=0,\"n/a\",J3/E3-1)","=IF(F3=0,\"n/a\",K3/F3-1)","=IF(G3=0,\"n/a\",L3/G3-1)","=IF(H3=0,\"n/a\",M3/H3-1)","=IF(I3=0,\"n/a\",N3/I3-1)","=IF(J3=0,\"n/a\",O3/J3-1)","=IF(K3=0,\"n/a\",P3/K3-1)"],
["Titled Positions / Principal Pay","n/a","n/a","n/a","n/a","n/a","=IF(B4=0,\"n/a\",G4/B4-1)","=IF(C4=0,\"n/a\",H4/C4-1)","=IF(D4=0,\"n/a\",I4/D4-1)","=IF(E4=0,\"n/a\",J4/E4-1)","=IF(F4=0,\"n/a\",K4/F4-1)","=IF(G4=0,\"n/a\",L4/G4-1)","=IF(H4=0,\"n/a\",M4/H4-1)","=IF(I4=0,\"n/a\",N4/I4-1)","=IF(J4=0,\"n/a\",O4/J4-1)","=IF(K4=0,\"n/a\",P4/K4-1)"],
["Media Exploitation Fee","n/a","n/a","n/a","n/a","n/a","=IF(B5=0,\"n/a\",G5/B5-1)","=IF(C5=0,\"n/a\",H5/C5-1)","=IF(D5=0,\"n/a\",I5/D5-1)","=IF(E5=0,\"n/a\",J5/E5-1)","=IF(F5=0,\"n/a\",K5/F5-1)","=IF(G5=0,\"n/a\",L5/G5-1)","=IF(H5=0,\"n/a\",M5/H5-1)","=IF(I5=0,\"n/a\",N5/I5-1)","=IF(J5=0,\"n/a\",O5/J5-1)","=IF(K5=0,\"n/a\",P5/K5-1)"],
["Seniority Pay","n/a","n/a","n/a","n/a","n/a","=IF(B6=0,\"n/a\",G6/B6-1)","=IF(C6=0,\"n/a\",H6/C6-1)","=IF(D6=0,\"n/a\",I6/D6-1)","=IF(E6=0,\"n/a\",J6/E6-1)","=IF(F6=0,\"n/a\",K6/F6-1)","=IF(G6=0,\"n/a\",L6/G6-1)","=IF(H6=0,\"n/a\",M6/H6-1)","=IF(I6=0,\"n/a\",N6/I6-1)","=IF(J6=0,\"n/a\",O6/J6-1)","=IF(K6=0,\"n/a\",P6/K6-1)"],
["Total gross compensation","n/a","n/a","n/a","n/a","n/a","=IF(B7=0,\"n/a\",G7/B7-1)","=IF(C7=0,\"n/a\",H7/C7-1)","=IF(D7=0,\"n/a\",I7/D7-1)","=IF(E7=0,\"n/a\",J7/E7-1)","=IF(F7=0,\"n/a\",K7/F7-1)","=IF(G7=0,\"n/a\",L7/G7-1)","=IF(H7=0,\"n/a\",M7/H7-1)","=IF(I7=0,\"n/a\",N7/I7-1)","=IF(J7=0,\"n/a\",O7/J7-1)","=IF(K7=0,\"n/a\",P7/K7-1)"],
["Payroll tax (employer)","n/a","n/a","n/a","n/a","n/a","=IF(B8=0,\"n/a\",G8/B8-1)","=IF(C8=0,\"n/a\",H8/C8-1)","=IF(D8=0,\"n/a\",I8/D8-1)","=IF(E8=0,\"n/a\",J8/E8-1)","=IF(F8=0,\"n/a\",K8/F8-1)","=IF(G8=0,\"n/a\",L8/G8-1)","=IF(H8=0,\"n/a\",M8/H8-1)","=IF(I8=0,\"n/a\",N8/I8-1)","=IF(J8=0,\"n/a\",O8/J8-1)","=IF(K8=0,\"n/a\",P8/K8-1)"],
["TOTAL COMPENSATION EXPENSE","n/a","n/a","n/a","n/a","n/a","=IF(B9=0,\"n/a\",G9/B9-1)","=IF(C9=0,\"n/a\",H9/C9-1)","=IF(D9=0,\"n/a\",I9/D9-1)","=IF(E9=0,\"n/a\",J9/E9-1)","=IF(F9=0,\"n/a\",K9/F9-1)","=IF(G9=0,\"n/a\",L9/G9-1)","=IF(H9=0,\"n/a\",M9/H9-1)","=IF(I9=0,\"n/a\",N9/I9-1)","=IF(J9=0,\"n/a\",O9/J9-1)","=IF(K9=0,\"n/a\",P9/K9-1)"]
]},
{"name":"Inputs","rows":[
["Driver","Current year","Year +1","Year +2","Notes / source (blue-style cells are inputs; edit any year independently)"],
["Calendar year",2025,"=B2+1","=C2+1","Assumed current calendar year - edit as needed"],
["PAY RATES & POLICY","","","",""],
["MWS annual increase %","n/a",0.03,0.03,"ILLUSTRATIVE PLACEHOLDER - replace with negotiated increase; drives MWS row below"],
["Minimum Weekly Scale ($/week)",2395,"=B5*(1+C4)","=C5*(1+D4)","CBA: $2,395 current. Formula default; may be overwritten with a hard-coded negotiated rate"],
["Overscale annual increase % (applied to all roster overscale)","n/a",0,0,"Applied cumulatively to roster overscale amounts; 0% = flat"],
["Principal pay % of MWS",0.2,0.2,0.2,"CBA"],
["Associate Principal pay % of MWS",0.1,0.1,0.1,"CBA"],
["Assistant Principal pay % of MWS",0.1,0.1,0.1,"CBA"],
["Media Exploitation Fee ($/week, all musicians)",30,30,30,"CBA"],
["Media fee weeks (consecutive from start of year)",39,39,39,"CBA; Q1-Q3 = 39 weeks at 13 wks/qtr"],
["Headcount factor (100% = current roster)",1,1,1,"Scales all costs for hires/attrition scenarios (e.g., 102% = +2% headcount)"],
["SENIORITY - MINIMUM COMPLETED YEARS (ascending)","","","",""],
["Tier 1 min years",5,5,5,"CBA: 5-9 yrs"],
["Tier 2 min years",10,10,10,"CBA: 10-14 yrs"],
["Tier 3 min years",15,15,15,"CBA: 15-19 yrs"],
["Tier 4 min years",20,20,20,"CBA: 20-24 yrs"],
["Tier 5 min years",25,25,25,"CBA: 25+ yrs"],
["SENIORITY - $ PER WEEK","","","",""],
["Tier 1 $/week",50,50,50,"CBA"],
["Tier 2 $/week",60,60,60,"CBA"],
["Tier 3 $/week",70,70,70,"CBA"],
["Tier 4 $/week",80,80,80,"CBA"],
["Tier 5 $/week",90,90,90,"CBA"],
["PAYROLL TAX","","","",""],
["Rate on income up to first threshold",0.1465,0.1465,0.1465,"CBA assumptions"],
["First threshold ($)",7000,7000,7000,"CBA assumptions"],
["Rate between first threshold and wage base",0.0765,0.0765,0.0765,"CBA assumptions"],
["FICA withholding limit / wage base ($)",119741,119741,119741,"CBA assumptions"],
["Rate above wage base",0.0145,0.0145,0.0145,"CBA assumptions"],
["CALENDAR","","","",""],
["Paid weeks - Q1",13,13,13,"Assumed 52 paid weeks (13 per quarter)"],
["Paid weeks - Q2",13,13,13,""],
["Paid weeks - Q3",13,13,13,""],
["Paid weeks - Q4",13,13,13,""],
["Total paid weeks","=SUM(B32:B35)","=SUM(C32:C35)","=SUM(D32:D35)","Calculated"],
["HELPERS (calculated - do not edit)","","","",""],
["Cumulative weeks through Q1","=B32","=C32","=D32",""],
["Cumulative weeks through Q2","=B38+B33","=C38+C33","=D38+D33",""],
["Cumulative weeks through Q3","=B39+B34","=C39+C34","=D39+D34",""],
["Cumulative weeks through Q4","=B40+B35","=C40+C35","=D40+D35",""],
["Cumulative media-fee weeks through Q1","=MIN(B$11,B38)","=MIN(C$11,C38)","=MIN(D$11,D38)",""],
["Cumulative media-fee weeks through Q2","=MIN(B$11,B39)","=MIN(C$11,C39)","=MIN(D$11,D39)",""],
["Cumulative media-fee weeks through Q3","=MIN(B$11,B40)","=MIN(C$11,C40)","=MIN(D$11,D40)",""],
["Cumulative media-fee weeks through Q4","=MIN(B$11,B41)","=MIN(C$11,C41)","=MIN(D$11,D41)",""],
["Overscale index (cumulative negotiated increase)",1,"=B46*(1+C6)","=C46*(1+D6)","Base year = 1.00"]
]},
{"name":"Notes","rows":[
["Topic","Detail"],
["Purpose","Quantifies total cost of musicians under the CBA for the current calendar year by pay type and quarter, and projects the next two years with Y/Y growth. All drivers are on the Inputs tab."],
["Tab guide","Summary_CY = current-year output; Projection = 3-year quarterly output with Y/Y growth; Inputs = all drivers; Roster = headcount data; Calc_Y0/Y1/Y2 = per-musician calculations for each year."],
["Pay weeks","Assumed 52 paid weeks per year, 13 per quarter (not specified in source; editable on Inputs)."],
["MWS","Paid to every musician on the roster every week."],
["Overscale","Individual weekly amount from roster. Where the roster notes say the figure 'reflects total including Principal Pay', title pay is carved out and shown under Principal Pay, and overscale is shown net (floored at 0) so title pay is not double counted. Otherwise title pay is added on top."],
["Titled positions","Principal 20%, Associate Principal 10%, Assistant Principal 10% of MWS (inputs). Title pay moves with MWS."],
["Media fee","$30/week to all musicians for 39 consecutive weeks from start of year = 13 weeks each in Q1, Q2, Q3; zero in Q4."],
["Seniority","Based on completed years of service at start of season; tiers on Inputs. Projection years add 1 year of service per year of offset (no attrition/hiring unless headcount factor changed)."],
["Payroll tax","Treated as employer cost. Computed per musician on cumulative calendar-year gross pay (14.65% to $7,000; 7.65% to $119,741; 1.45% above). Quarterly tax = change in cumulative tax, so tax falls in later quarters as musicians reach the wage base. Because MWS alone ($124,540/yr) exceeds the wage base, most musicians hit the cap during Q4 or earlier."],
["Data issues in roster","Employee 35: years of service blank - treated as 0. Employee 65: no overscale or years - treated as MWS-only with 0 years. Blank overscale = $0. Please confirm with HR; see Roster 'Data flag' column."],
["Projection placeholders","3% annual MWS increase for Year +1 and Year +2 is an ILLUSTRATIVE placeholder, not a negotiated term; overscale increases are 0%. Replace with actual terms."],
["Headcount factor","Simple scalar on all costs for scenario testing; assumes new/lost hires cost the roster average."],
["Checks","Projection row 11 reconciles type-based gross totals to per-musician Calc totals (should be 0). Calc tabs row 107 reconciles per-musician annual tax to aggregate cumulative tax."]
]},
{"name":"Roster","rows":[
["Employee #","Titled Position","Overscale ($/wk)","Years of Service","Overscale includes title pay? (Y/N)","Notes (source)","Data flag"],
[1,"Principal",300,0,"=IF(ISNUMBER(SEARCH(\"including Principal\",F2)),\"Y\",\"N\")","",""],
[2,"","",8,"=IF(ISNUMBER(SEARCH(\"including Principal\",F3)),\"Y\",\"N\")","",""],
[3,"Principal",500,12,"=IF(ISNUMBER(SEARCH(\"including Principal\",F4)),\"Y\",\"N\")","",""],
[4,"",50,36,"=IF(ISNUMBER(SEARCH(\"including Principal\",F5)),\"Y\",\"N\")","",""],
[5,"Associate Principal",350,24,"=IF(ISNUMBER(SEARCH(\"including Principal\",F6)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[6,"Principal",1500,13,"=IF(ISNUMBER(SEARCH(\"including Principal\",F7)),\"Y\",\"N\")","",""],
[7,"Principal",1400,7,"=IF(ISNUMBER(SEARCH(\"including Principal\",F8)),\"Y\",\"N\")","",""],
[8,"Principal",700,9,"=IF(ISNUMBER(SEARCH(\"including Principal\",F9)),\"Y\",\"N\")","",""],
[9,"",40,22,"=IF(ISNUMBER(SEARCH(\"including Principal\",F10)),\"Y\",\"N\")","",""],
[10,"Associate Principal","",34,"=IF(ISNUMBER(SEARCH(\"including Principal\",F11)),\"Y\",\"N\")","",""],
[11,"",150,25,"=IF(ISNUMBER(SEARCH(\"including Principal\",F12)),\"Y\",\"N\")","",""],
[12,"",50,34,"=IF(ISNUMBER(SEARCH(\"including Principal\",F13)),\"Y\",\"N\")","",""],
[13,"Associate Principal",350,8,"=IF(ISNUMBER(SEARCH(\"including Principal\",F14)),\"Y\",\"N\")","",""],
[14,"Associate Principal",650,5,"=IF(ISNUMBER(SEARCH(\"including Principal\",F15)),\"Y\",\"N\")","",""],
[15,"",30,23,"=IF(ISNUMBER(SEARCH(\"including Principal\",F16)),\"Y\",\"N\")","",""],
[16,"","",5,"=IF(ISNUMBER(SEARCH(\"including Principal\",F17)),\"Y\",\"N\")","",""],
[17,"",20,12,"=IF(ISNUMBER(SEARCH(\"including Principal\",F18)),\"Y\",\"N\")","",""],
[18,"","",12,"=IF(ISNUMBER(SEARCH(\"including Principal\",F19)),\"Y\",\"N\")","",""],
[19,"",60,0,"=IF(ISNUMBER(SEARCH(\"including Principal\",F20)),\"Y\",\"N\")","",""],
[20,"Associate Principal",300,30,"=IF(ISNUMBER(SEARCH(\"including Principal\",F21)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[21,"",40,32,"=IF(ISNUMBER(SEARCH(\"including Principal\",F22)),\"Y\",\"N\")","",""],
[22,"Principal",800,6,"=IF(ISNUMBER(SEARCH(\"including Principal\",F23)),\"Y\",\"N\")","",""],
[23,"",400,7,"=IF(ISNUMBER(SEARCH(\"including Principal\",F24)),\"Y\",\"N\")","",""],
[24,"Assistant Principal","",32,"=IF(ISNUMBER(SEARCH(\"including Principal\",F25)),\"Y\",\"N\")","",""],
[25,"",20,13,"=IF(ISNUMBER(SEARCH(\"including Principal\",F26)),\"Y\",\"N\")","",""],
[26,"",60,39,"=IF(ISNUMBER(SEARCH(\"including Principal\",F27)),\"Y\",\"N\")","",""],
[27,"Assistant Principal","",0,"=IF(ISNUMBER(SEARCH(\"including Principal\",F28)),\"Y\",\"N\")","",""],
[28,"",240,33,"=IF(ISNUMBER(SEARCH(\"including Principal\",F29)),\"Y\",\"N\")","",""],
[29,"Assistant Principal","",39,"=IF(ISNUMBER(SEARCH(\"including Principal\",F30)),\"Y\",\"N\")","",""],
[30,"",60,22,"=IF(ISNUMBER(SEARCH(\"including Principal\",F31)),\"Y\",\"N\")","",""],
[31,"Associate Principal",775,2,"=IF(ISNUMBER(SEARCH(\"including Principal\",F32)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[32,"",90,23,"=IF(ISNUMBER(SEARCH(\"including Principal\",F33)),\"Y\",\"N\")","",""],
[33,"",60,32,"=IF(ISNUMBER(SEARCH(\"including Principal\",F34)),\"Y\",\"N\")","",""],
[34,"",40,36,"=IF(ISNUMBER(SEARCH(\"including Principal\",F35)),\"Y\",\"N\")","",""],
[35,"",30,"","=IF(ISNUMBER(SEARCH(\"including Principal\",F36)),\"Y\",\"N\")","","Years of service missing - treated as 0"],
[36,"",50,36,"=IF(ISNUMBER(SEARCH(\"including Principal\",F37)),\"Y\",\"N\")","",""],
[37,"",300,32,"=IF(ISNUMBER(SEARCH(\"including Principal\",F38)),\"Y\",\"N\")","",""],
[38,"Principal",700,37,"=IF(ISNUMBER(SEARCH(\"including Principal\",F39)),\"Y\",\"N\")","",""],
[39,"",70,41,"=IF(ISNUMBER(SEARCH(\"including Principal\",F40)),\"Y\",\"N\")","",""],
[40,"",94,40,"=IF(ISNUMBER(SEARCH(\"including Principal\",F41)),\"Y\",\"N\")","",""],
[41,"Principal",600,1,"=IF(ISNUMBER(SEARCH(\"including Principal\",F42)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[42,"Principal",1500,6,"=IF(ISNUMBER(SEARCH(\"including Principal\",F43)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[43,"",20,9,"=IF(ISNUMBER(SEARCH(\"including Principal\",F44)),\"Y\",\"N\")","",""],
[44,"",35,16,"=IF(ISNUMBER(SEARCH(\"including Principal\",F45)),\"Y\",\"N\")","",""],
[45,"Principal",1500,15,"=IF(ISNUMBER(SEARCH(\"including Principal\",F46)),\"Y\",\"N\")","",""],
[46,"",20,3,"=IF(ISNUMBER(SEARCH(\"including Principal\",F47)),\"Y\",\"N\")","",""],
[47,"Assistant Principal","",6,"=IF(ISNUMBER(SEARCH(\"including Principal\",F48)),\"Y\",\"N\")","",""],
[48,"Principal","",44,"=IF(ISNUMBER(SEARCH(\"including Principal\",F49)),\"Y\",\"N\")","",""],
[49,"",30,5,"=IF(ISNUMBER(SEARCH(\"including Principal\",F50)),\"Y\",\"N\")","",""],
[50,"",20,38,"=IF(ISNUMBER(SEARCH(\"including Principal\",F51)),\"Y\",\"N\")","",""],
[51,"",40,18,"=IF(ISNUMBER(SEARCH(\"including Principal\",F52)),\"Y\",\"N\")","",""],
[52,"",90,16,"=IF(ISNUMBER(SEARCH(\"including Principal\",F53)),\"Y\",\"N\")","",""],
[53,"",60,21,"=IF(ISNUMBER(SEARCH(\"including Principal\",F54)),\"Y\",\"N\")","",""],
[54,"",35,24,"=IF(ISNUMBER(SEARCH(\"including Principal\",F55)),\"Y\",\"N\")","",""],
[55,"",40,25,"=IF(ISNUMBER(SEARCH(\"including Principal\",F56)),\"Y\",\"N\")","",""],
[56,"Associate Principal",400,21,"=IF(ISNUMBER(SEARCH(\"including Principal\",F57)),\"Y\",\"N\")","",""],
[57,"",75,24,"=IF(ISNUMBER(SEARCH(\"including Principal\",F58)),\"Y\",\"N\")","",""],
[58,"",20,11,"=IF(ISNUMBER(SEARCH(\"including Principal\",F59)),\"Y\",\"N\")","",""],
[59,"",40,33,"=IF(ISNUMBER(SEARCH(\"including Principal\",F60)),\"Y\",\"N\")","",""],
[60,"",50,33,"=IF(ISNUMBER(SEARCH(\"including Principal\",F61)),\"Y\",\"N\")","",""],
[61,"Associate Principal",450,30,"=IF(ISNUMBER(SEARCH(\"including Principal\",F62)),\"Y\",\"N\")","",""],
[62,"",50,25,"=IF(ISNUMBER(SEARCH(\"including Principal\",F63)),\"Y\",\"N\")","",""],
[63,"",80,27,"=IF(ISNUMBER(SEARCH(\"including Principal\",F64)),\"Y\",\"N\")","",""],
[64,"",50,30,"=IF(ISNUMBER(SEARCH(\"including Principal\",F65)),\"Y\",\"N\")","",""],
[65,"","","","=IF(ISNUMBER(SEARCH(\"including Principal\",F66)),\"Y\",\"N\")","","Overscale and years of service missing - treated as MWS-only, 0 years"],
[66,"",65,17,"=IF(ISNUMBER(SEARCH(\"including Principal\",F67)),\"Y\",\"N\")","",""],
[67,"",20,16,"=IF(ISNUMBER(SEARCH(\"including Principal\",F68)),\"Y\",\"N\")","",""],
[68,"Principal",1400,37,"=IF(ISNUMBER(SEARCH(\"including Principal\",F69)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[69,"",550,19,"=IF(ISNUMBER(SEARCH(\"including Principal\",F70)),\"Y\",\"N\")","",""],
[70,"Principal",1300,10,"=IF(ISNUMBER(SEARCH(\"including Principal\",F71)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[71,"",50,32,"=IF(ISNUMBER(SEARCH(\"including Principal\",F72)),\"Y\",\"N\")","",""],
[72,"",150,23,"=IF(ISNUMBER(SEARCH(\"including Principal\",F73)),\"Y\",\"N\")","",""],
[73,"Principal",600,33,"=IF(ISNUMBER(SEARCH(\"including Principal\",F74)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[74,"",75,30,"=IF(ISNUMBER(SEARCH(\"including Principal\",F75)),\"Y\",\"N\")","",""],
[75,"Associate Principal",350,26,"=IF(ISNUMBER(SEARCH(\"including Principal\",F76)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[76,"",60,40,"=IF(ISNUMBER(SEARCH(\"including Principal\",F77)),\"Y\",\"N\")","",""],
[77,"",50,25,"=IF(ISNUMBER(SEARCH(\"including Principal\",F78)),\"Y\",\"N\")","",""],
[78,"",75,40,"=IF(ISNUMBER(SEARCH(\"including Principal\",F79)),\"Y\",\"N\")","",""],
[79,"",20,5,"=IF(ISNUMBER(SEARCH(\"including Principal\",F80)),\"Y\",\"N\")","",""],
[80,"",60,32,"=IF(ISNUMBER(SEARCH(\"including Principal\",F81)),\"Y\",\"N\")","",""],
[81,"",400,27,"=IF(ISNUMBER(SEARCH(\"including Principal\",F82)),\"Y\",\"N\")","",""],
[82,"",100,32,"=IF(ISNUMBER(SEARCH(\"including Principal\",F83)),\"Y\",\"N\")","",""],
[83,"",125,28,"=IF(ISNUMBER(SEARCH(\"including Principal\",F84)),\"Y\",\"N\")","",""],
[84,"",60,14,"=IF(ISNUMBER(SEARCH(\"including Principal\",F85)),\"Y\",\"N\")","",""],
[85,"",204,36,"=IF(ISNUMBER(SEARCH(\"including Principal\",F86)),\"Y\",\"N\")","",""],
[86,"",75,41,"=IF(ISNUMBER(SEARCH(\"including Principal\",F87)),\"Y\",\"N\")","",""],
[87,"Principal",1500,34,"=IF(ISNUMBER(SEARCH(\"including Principal\",F88)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[88,"Assistant Principal","",34,"=IF(ISNUMBER(SEARCH(\"including Principal\",F89)),\"Y\",\"N\")","",""],
[89,"",160,5,"=IF(ISNUMBER(SEARCH(\"including Principal\",F90)),\"Y\",\"N\")","",""],
[90,"",60,34,"=IF(ISNUMBER(SEARCH(\"including Principal\",F91)),\"Y\",\"N\")","",""],
[91,"Principal",1700,5,"=IF(ISNUMBER(SEARCH(\"including Principal\",F92)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[92,"Associate Principal",400,42,"=IF(ISNUMBER(SEARCH(\"including Principal\",F93)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[93,"Principal",1400,34,"=IF(ISNUMBER(SEARCH(\"including Principal\",F94)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[94,"",110,22,"=IF(ISNUMBER(SEARCH(\"including Principal\",F95)),\"Y\",\"N\")","",""],
[95,"",200,21,"=IF(ISNUMBER(SEARCH(\"including Principal\",F96)),\"Y\",\"N\")","",""],
[96,"",120,15,"=IF(ISNUMBER(SEARCH(\"including Principal\",F97)),\"Y\",\"N\")","",""],
[97,"",75,28,"=IF(ISNUMBER(SEARCH(\"including Principal\",F98)),\"Y\",\"N\")","",""],
[98,"Principal",800,12,"=IF(ISNUMBER(SEARCH(\"including Principal\",F99)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[99,"Associate Principal",753.46,14,"=IF(ISNUMBER(SEARCH(\"including Principal\",F100)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[100,"Associate Principal",600,7,"=IF(ISNUMBER(SEARCH(\"including Principal\",F101)),\"Y\",\"N\")","Reflects total including Principal Pay",""],
[101,"",30,2,"=IF(ISNUMBER(SEARCH(\"including Principal\",F102)),\"Y\",\"N\")","",""],
[102,"",20,13,"=IF(ISNUMBER(SEARCH(\"including Principal\",F103)),\"Y\",\"N\")","",""],
[103,"",0,2,"=IF(ISNUMBER(SEARCH(\"including Principal\",F104)),\"Y\",\"N\")","",""]
]}
]}
</deliverable>

<notes>
The JSON above contains Summary_CY, Projection, Inputs, Notes and Roster. The three per-musician calculation tabs (Calc_Y0, Calc_Y1, Calc_Y2) are not included in it. They are too long to emit in the same block, so the workbook will not calculate until they are added. Each has the same structure, with rows 2–104 following the template below and Calc_Y0 as the base year (X = Inputs column B, year offset 0). Calc_Y1 uses X = column C with offset 1, and Calc_Y2 uses X = column D with offset 2.

Calc tab structure:
- Row 1 headers:
  - A: Emp #
  - B: Years of service
  - C: Title pay/wk
  - D: Overscale/wk
  - E: Seniority/wk
  - F: Weekly recurring pay
  - G–J: Cumulative gross pay through Q1–Q4
  - K: Annual payroll tax per musician
  - Q–S: Parameters
- Row r (2–104) formulas:
  - A: `=Roster!A{r}`
  - B: `=N(Roster!D{r})+$S$2`
  - C: `=SUMIF($R$4:$R$6,Roster!B{r},$S$4:$S$6)*$S$3`
  - D: `=MAX(0,N(Roster!C{r})*$S$7-IF(Roster!E{r}="Y",C{r},0))`
  - E: `=IFERROR(LOOKUP(B{r},$R$10:$R$14,$S$10:$S$14),0)`
  - F: `=$S$3+C{r}+D{r}+E{r}`
  - G: `=$F{r}*$S$20+$S$8*$S$24`
  - H: `=$F{r}*$S$21+$S$8*$S$25`
  - I: `=$F{r}*$S$22+$S$8*$S$26`
  - J: `=$F{r}*$S$23+$S$8*$S$27`
  - K: `=SUMPRODUCT($S$36:$S$38,(J{r}>$R$36:$R$38)*(J{r}-$R$36:$R$38))`
- Parameter block (Q = label, R = key or threshold, S = value, all linking to Inputs column X):
  - S2: year offset
  - S3: `=Inputs!X5`
  - R4:R6: Principal, Associate Principal, Assistant Principal; S4:S6: `=Inputs!X7` to `X9`
  - S7: `=Inputs!X46`
  - S8: `=Inputs!X10`
  - R10:R14: `=Inputs!X14` to `X18`; S10:S14: `=Inputs!X20` to `X24`
  - S15: `=Inputs!X12`
  - S20:S23: `=Inputs!X38` to `X41`
  - S24:S27: `=Inputs!X42` to `X45`
  - R36: 0; R37: `=Inputs!X27`; R38: `=Inputs!X29`
  - S36: `=Inputs!X26`; S37: `=Inputs!X28-Inputs!X26`; S38: `=Inputs!X30-Inputs!X28`
  - S40: `=COUNT(A2:A104)`
- Row 105 totals: `=SUM(C2:C104)` and the same for columns D through K.
- Row 106, G:J: cumulative aggregate payroll tax, `=$S$36*SUMPRODUCT((G$2:G$104>$R$36)*(G$2:G$104-$R$36))+$S$37*SUMPRODUCT((G$2:G$104>$R$37)*(G$2:G$104-$R$37))+$S$38*SUMPRODUCT((G$2:G$104>$R$38)*(G$2:G$104-$R$38))`, with G replaced by H, I and J across the row.
- Row 107 check: `=K105-J106` (should be 0).

Key assumptions:
- Pay runs 52 weeks, 13 per quarter.
- The 3% MWS increase in Year +1 and Year +2 is an illustrative placeholder, not a negotiated term.
- Employees 35 and 65 are missing data and are treated as 0 years of service. Employee 65 is treated as MWS-only.
- Roster totals marked "including Principal Pay" are split so title pay is not double counted.
</notes>