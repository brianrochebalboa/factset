import json
B='/factset#!'
H=B+'/home'; W=B+'/home/watchlist'; CO=B+'/company/{tkr}'; SC=B+'/screener'; PO=B+'/portfolio'; AS=B+'/assistant'; OW=B+'/ownership'; DO=B+'/documents'; OP=B+'/options'
def acct(id,name,share,rate,meta): return {"id":id,"name":name,"share":share,"visitRate":rate,"metadata":{**meta,"demo_environment":"factset"}}
accounts=[
 acct("fs-acct-crestmoor","Crestmoor Asset Management",0.27,0.80,{"segment":"Institutional Buyside","firm_type":"Institutional Asset Manager","asv":3200000,"seats_licensed":260,"region":"Americas","renewal_quarter":"FY27 Q2","packages":"Workstation; Portfolio Analytics; Estimates; Ownership"}),
 acct("fs-acct-harborline","Harborline Capital",0.18,0.75,{"segment":"Institutional Buyside","firm_type":"Hedge Fund","asv":1850000,"seats_licensed":120,"region":"Americas","renewal_quarter":"FY27 Q1","packages":"Workstation; Estimates; Document Search; Options"}),
 acct("fs-acct-alderbank","Alder Bank Wealth",0.2,0.70,{"segment":"Wealth","firm_type":"Wealth Manager","asv":1400000,"seats_licensed":180,"region":"Americas","renewal_quarter":"FY27 Q3","packages":"Workstation; Wealth Advisor Suite"}),
 acct("fs-acct-northgate","Northgate Pension Fund",0.07,0.30,{"segment":"Institutional Buyside","firm_type":"Asset Owner","asv":650000,"seats_licensed":40,"region":"Americas","renewal_quarter":"FY27 Q2","packages":"Workstation; Portfolio Analytics"}),
 acct("fs-acct-veldtmark","Veldtmark Partners",0.13,0.55,{"segment":"Institutional Buyside","firm_type":"Institutional Asset Manager","asv":980000,"seats_licensed":75,"region":"EMEA","renewal_quarter":"FY27 Q4","packages":"Workstation; Portfolio Analytics; Ownership"}),
 acct("fs-acct-kestrelbay","Kestrel Bay Securities",0.15,0.60,{"segment":"Dealmakers","firm_type":"Investment Bank","asv":1150000,"seats_licensed":95,"region":"APAC","renewal_quarter":"FY27 Q1","packages":"Workstation; Ownership; Document Search; Estimates"}),
]
PM,RA,TR,FA,QA,IB="Portfolio Manager","Buy-Side Research Analyst","Buy-Side Trader","Financial Advisor","Quantitative Analyst","Investment Banking Associate"
def R(role,share,jf,sen): return {"role":role,"share":share,"metadata":{"job_function":jf,"seniority":sen,"platform":"FactSet Web (demo)","demo_environment":"factset"}}
roles=[R(RA,0.30,"Research","Mid-level"),R(PM,0.20,"Portfolio Management","Senior"),R(FA,0.22,"Wealth Management","Senior"),R(TR,0.10,"Trading","Mid-level"),R(QA,0.08,"Quant Research","Mid-level"),R(IB,0.10,"Banking","Junior")]
def L(path,**k): return {"load":path,**k}
def C(key,**x): return {"click":key,**x}
def T(key,**x): return {"type":key,**x}
def Wt(a,b): return {"wait":[a,b]}
EXPORT_TAIL=[C("btn-export"),Wt(4,12),C("export-dataset",p=0.5),{"guide":0},
 {"stuck":{"on":"btn-export-confirm","chance":{"guided":0.12,"unguided":0.75},"giveUp":{"guided":0.25,"unguided":0.8}}},
 C("export-template"),Wt(2,6),C("btn-export-confirm",exit={"guided":0.02,"unguided":0.05}),
 {"track":"company_export","props":{"ticker":"{tkr}","format":"xlsx","template":"standard"}}]
journeys=[
 {"id":"SCREEN_TO_EXPORT","roles":[RA,PM,QA,IB],"weight":4,"guide":"export-template-tip","steps":[
   L(H),C("nav-screener"),L(SC),Wt(5,15),C("f-sector",p=0.7),T("f-mcap",p=0.4),T("f-pe",p=0.3),
   C("btn-run-screen",exit=0.08),{"track":"screen_run","props":{"source":"criteria"}},Wt(8,25),
   C("screen-row",exit=0.1),L(CO),Wt(10,40),C("tab-financials",p=0.6),C("tab-estimates",p=0.4),Wt(5,20)]+EXPORT_TAIL},
 {"id":"COMPANY_RESEARCH","roles":[RA,PM,IB],"weight":3,"steps":[
   L(H),T("cmd-input",p=0.6),C("nav-company"),L(CO),Wt(15,60),C("tab-financials",p=0.8),Wt(10,40),C("tab-estimates",p=0.7),
   C("btn-add-watchlist",p=0.25),C("btn-set-alert",p=0.12)]},
 {"id":"PORTFOLIO_REVIEW","roles":[PM,QA],"weight":4,"steps":[
   L(H),C("nav-portfolio"),L(PO),Wt(20,60),C("port-benchmark",p=0.4),C("btn-run-attribution",p=0.7),
   C("btn-port-risk",p=0.3),Wt(10,30),C("holdings-row",p=0.5)]},
 {"id":"ADVISOR_CLIENT_PREP","roles":[FA],"weight":5,"agent":{"p":0.3,"turns":[1,2],"react":{"positive":0.5,"negative":0.1}},"steps":[
   L(H),C("ws-tab-watchlist"),L(W),Wt(10,40),C("watchlist-row",p=0.7),C("btn-news-filter",p=0.2),
   C("home-prompt-1",p=0.35),Wt(5,15),C("nav-company",p=0.3)]},
 {"id":"MARKET_MONITOR","roles":[TR,PM,FA],"weight":3,"steps":[
   L(H),Wt(20,90),C("indices-row",p=0.7),C("commodities-row",p=0.4),C("btn-alerts",p=0.3),C("btn-save-workspace",p=0.05)]},
 {"id":"ASK_ASSISTANT","roles":[RA,PM,FA,TR,QA,IB],"weight":2,"agent":{"turns":[1,3],"react":{"positive":0.45,"negative":0.15}},"steps":[
   L(H),C("nav-assistant"),L(AS),Wt(4,12),C("assistant-prompt-1",p=0.4),C("assistant-prompt-2",p=0.25),C("assistant-prompt-3",p=0.2),
   T("assistant-input",p=0.5),C("assistant-send",p=0.5),{"track":"assistant_prompt","props":{"matched":True,"persona":"{role}"}},Wt(4,12),
   C("fb-up",p=0.45),C("fb-down",p=0.15),C("btn-new-chat",p=0.1)]},
 {"id":"QUANT_SCREEN","roles":[QA],"weight":3,"steps":[
   L(H),C("nav-screener"),L(SC),T("f-mcap"),T("f-pe"),T("f-dy",p=0.6),T("f-beta",p=0.5),C("btn-run-screen"),{"track":"screen_run","props":{"source":"criteria"}},
   Wt(10,30),C("btn-export-screen",p=0.6),C("btn-save-screen",p=0.3)]},
 {"id":"OWNERSHIP_CHECK","roles":[IB,RA],"weight":1,"steps":[
   L(H),C("nav-ownership"),L(OW),T("own-ticker",p=0.6),C("own-type",p=0.3),C("btn-run-ownership"),Wt(10,30),C("btn-own-export",p=0.3)]},
 {"id":"DOCUMENT_SEARCH","roles":[RA,IB],"weight":0.6,"steps":[
   L(H),C("nav-documents"),L(DO),T("doc-query"),C("doc-source",p=0.4),C("btn-doc-search"),Wt(10,40),C("btn-doc-transcripts",p=0.3)]},
 {"id":"OPTIONS_STRATEGY","roles":[TR],"weight":0.5,"steps":[
   L(H),C("nav-options"),L(OP),T("opt-ticker",p=0.5),C("opt-strategy"),C("btn-build-strategy",exit=0.3),C("btn-opt-chain",p=0.3)]},
]
def X(prompt,response,tools,roles=None,suggested=False,neg=False):
  x={"prompt":prompt,"response":response,"tools":tools}
  if neg: x["neg"]=True
  if roles: x["roles"]=roles
  if suggested: x["suggested"]=True
  return x
# Ask Meridian (Agent Analytics). All companies and figures are simulated.
exchanges=[
 X("Summarize Northwind Systems last quarter","Northwind Systems reported quarterly revenue of $12.4B, up 14% year over year and ahead of the $12.1B consensus. Gross margin expanded 120 bps to 68.9%. Management raised full-year guidance to $49.5B to $50.2B.",["get_transcript","get_estimates","search_filings"],suggested=True),
 X("Compare margins for NRTH and SLTE","Northwind runs a 68.4% gross margin and about 31% operating margin, versus 35.9% and 16% at Slate Industrial. Slate has added about 180 bps of operating margin over two years as services grow.",["get_fundamentals","compare_companies"],suggested=True),
 X("Which holdings carry the most rate exposure?","Quanta Grid Utilities (5.5% weight) and Avalon Financial Group (7.4%) carry the most rate sensitivity, 12.9% of the portfolio combined. A 50 bp parallel rise in yields would cost an estimated 14 bps of return.",["get_portfolio_holdings","run_risk_model"],[PM,QA,FA],suggested=True),
 X("Find dividend payers yielding above 3%","Three names yield above 3%: Brookstone Energy (3.9%), Quanta Grid Utilities (3.6%) and Marrowood Foods (3.2%). I set the screen up for you in the Screener.",["run_screen","get_dividend_history"],suggested=True),
 X("What changed in consensus for {tkr} this week?","Consensus FY27 EPS for {tkr} moved up 1.8% this week on 4 revisions (3 up, 1 down). Revenue estimates were flat. The biggest change came after the investor day update on margins.",["get_estimates","get_revisions"],[RA,PM,IB]),
 X("Build me a comp table for {tkr} vs peers on EV/EBITDA","Here is a 6-company comp set for {tkr}: median NTM EV/EBITDA 11.2x, {tkr} trades at 12.6x, a 12% premium. The premium narrowed from 18% three months ago. Open it in the Screener to export.",["get_peers","get_fundamentals","compare_companies"],[RA,IB]),
 X("Who are the top holders of {tkr} and who added last quarter?","The top 5 holders own 21.4% of {tkr}. Seawall Capital added 2.9k shares (+22%) last quarter and Lakeshore Mutual Funds added 560. Granite Peak Advisors trimmed 840.",["get_ownership","get_holder_changes"],[IB,RA]),
 X("Find mentions of pricing pressure in {tkr} earnings calls","3 of the last 4 {tkr} earnings calls mention pricing pressure, most recently in Q3 where the CFO tied it to promotional activity in two regions. Want the transcript excerpts?",["search_transcripts"],[RA,IB]),
 X("Why did my portfolio underperform the benchmark last month?","Global Core Equity trailed the benchmark by 46 bps. Stock selection in Financials cost 31 bps (Avalon Financial Group) and an underweight in Energy cost 22 bps. Allocation to Technology added 9 bps.",["get_portfolio_holdings","run_attribution"],[PM,QA]),
 X("Show factor exposures for Global Core Equity","The portfolio is tilted to Quality (+0.42) and Momentum (+0.18) and underweight Value (-0.31). Beta to the benchmark is 0.96. Rate sensitivity is concentrated in Utilities and Financials.",["run_risk_model"],[PM,QA]),
 X("Backtest a low-volatility, high-yield screen over 5 years","A screen for the lowest beta quintile with yield above 2.5% returned 7.9% annualized over 5 years vs 9.4% for the benchmark, with 28% lower volatility and a max drawdown of 14%.",["run_screen","run_backtest"],[QA]),
 X("Prep talking points on rate cuts for a retiree client","For a retiree client: rate cuts lower yields on new cash and CDs, support bond prices they already hold, and tend to help dividend payers. Their portfolio has 38% in fixed income with 4.1 years duration.",["get_portfolio_holdings","get_market_commentary"],[FA]),
 X("Summarize today's market for my client meeting","Equities are up 0.6% led by Technology, the 10-year yield is down 6 bps to 4.12%, and oil is off 1.4%. Two of your client watchlist names report earnings this week: NRTH and MRWD.",["get_market_summary","get_watchlist"],[FA,TR,PM]),
 X("What is implied volatility doing on {tkr} ahead of earnings?","30-day implied volatility on {tkr} is 38%, up from 29% a week ago, and the options market prices a 6.2% move on earnings. Historical average move is 4.8%.",["get_options_chain","get_implied_vol"],[TR]),
 X("Export the last 8 quarters of {tkr} financials to Excel","I can't export directly. Open {tkr} in Company, choose Export to Excel, then pick a template. The export will include income statement, balance sheet and cash flow for 8 quarters.",["get_fundamentals"],[RA,PM,IB,QA]),
 X("Give me a real-time quote and Level 2 book for {tkr}","I don't have streaming or intraday data in this assistant. Prices here are end-of-day. Open {tkr} in Company or use the command bar for live quotes.",["get_fundamentals"],[TR,PM],neg=True),
 X("Buy 5,000 shares of {tkr} at the market","I can't place or route orders. I can show {tkr}'s recent volume and spread if that helps your execution.",[],[TR,PM],neg=True),
 X("Build a full DCF model for {tkr} with 5-year projections","I can't build a full DCF. I can pull consensus estimates and historical free cash flow for {tkr} that you could use as inputs.",["get_estimates","get_fundamentals"],[RA,IB,QA],neg=True),
 X("Pull the latest 13F for Harborview Partners","I couldn't find a filer named Harborview Partners. Check the name or try the Ownership tab to search holders.",["search_filings"],[IB,RA,PM],neg=True),
 X("Which of my accounts hold {tkr}?","I can only see the Global Core Equity model portfolio in this demo, not individual client accounts. {tkr} is a 3.1% weight there.",["get_portfolio_holdings"],[FA,PM]),
]
agent={"agentId":"KzDk9_YKggPngr1IETREiGPwv7Q","models":["claude-sonnet-4-5","claude-sonnet-4-5","claude-haiku-4-5"],"url":"/factset#!/assistant","exchanges":exchanges}
story={"story":"factset-meridian-demo","subscriptionId":"5805819337834496","appId":"Balboa Partner Sub (default app)",
 "seed":"fs-1","start":"2026-12-18","days":5,
 "population":{"size":150,"idPrefix":"fs-","holdoutPct":0.2,"visitsPerDay":[1,3],"accounts":accounts,"roles":roles},
 "agent":agent,
 "guides":{"launch":"2026-12-21","items":{"export-template-tip":{"guideId":"P6yT2eCRQTEJYCF3c98d1m8LZyA","stepIds":["CdspUyGFtRRRplfbMmoWZXwo1kM"]}}},
 "trackEvents":["company_export","screen_run","assistant_prompt"],
 "pace":{"guided":0.7,"unguided":1.3},"keepGapsSeconds":20,"journeys":journeys}
json.dump(story,open('story.json','w'),indent=1)
