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
 {"id":"ADVISOR_CLIENT_PREP","roles":[FA],"weight":5,"steps":[
   L(H),C("ws-tab-watchlist"),L(W),Wt(10,40),C("watchlist-row",p=0.7),C("btn-news-filter",p=0.2),
   C("home-prompt-1",p=0.35),Wt(5,15),C("nav-company",p=0.3)]},
 {"id":"MARKET_MONITOR","roles":[TR,PM,FA],"weight":3,"steps":[
   L(H),Wt(20,90),C("indices-row",p=0.7),C("commodities-row",p=0.4),C("btn-alerts",p=0.3),C("btn-save-workspace",p=0.05)]},
 {"id":"ASK_ASSISTANT","roles":[RA,PM,FA,TR,QA,IB],"weight":2,"steps":[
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
story={"story":"factset-meridian-demo","subscriptionId":"5805819337834496","appId":"Balboa Partner Sub (default app)",
 "seed":"fs-1","start":"2026-12-18","days":5,
 "population":{"size":150,"idPrefix":"fs-","holdoutPct":0.2,"visitsPerDay":[1,3],"accounts":accounts,"roles":roles},
 "guides":{"launch":"2026-12-21","items":{"export-template-tip":{"guideId":"","stepIds":[]}}},
 "trackEvents":["company_export","screen_run","assistant_prompt"],
 "pace":{"guided":0.7,"unguided":1.3},"keepGapsSeconds":20,"journeys":journeys}
json.dump(story,open('story.json','w'),indent=1)
