"""Writes every number, table and figure of the paper from released files and saved model answers.  BENCH must point at the release the paper describes."""
import json, collections, math, sys, re, numpy as np
from load import *
from codex1 import flip, bh
import os
tt_=lambda f:r"\texttt{%s}"%f.replace("_",r"\_")
T="tex/tables/"; N={}; rng=np.random.default_rng(3)
def put(k,v): N[k]=v if isinstance(v,str) else "{:,}".format(v)
pc=lambda x,d=1:"%.*f"%(d,100*x)
esc=lambda s:str(s).replace("&","\\&").replace("%","\\%").replace("_","\\_").replace("$","\\$").replace("#","\\#")
def table(name,rows): open(T+name+".tex","w").write("\n".join(" & ".join(map(str,r))+r" \\" if isinstance(r,(list,tuple)) else r for r in rows)+"\n")
# --- the dataset, counted from the parquet files
A=f"(select * from '{REL}/items/*/part-0.parquet' union all by name select * from '{REL}/real_errors/test/part-0.parquet')"
G=f"'{REL}/items/*/part-0.parquet'"; RE=f"'{REL}/real_errors/test/part-0.parquet'"
tot=q(f"select count(*),count(distinct family),count(distinct vertical),count(distinct \"group\") from {A}")[0]; sp=dict(q(f"select split,count(*) from {G} group by 1")); gen=sum(sp.values()); real=q(f"select count(*) from {RE}")[0][0]
put("Total",tot[0]);put("Kinds",tot[1]);put("Areas",tot[2]);put("SplitKeys",q(f"select count(distinct \"group\") from {G}")[0][0]);put("Generated",gen);put("RealErrors",real);put("Train",sp["train"]);put("Valid",sp["validation"]);put("Test",sp["test"]);put("AllTest",sp["test"]+real)
src=sorted({s for (x,) in q(f"select distinct source from {A}") for s in x.split(",")}); put("Sources",len(src)); put("GenKinds",q(f"select count(distinct family) from {G}")[0][0])
OR={"publisher_field":"Publisher","injected_error":"Injected","arithmetic":"Arithmetic","later_record":"Later"}
for o,n in q(f"select label_origin,count(*) from {G} group by 1"): put("Or"+OR[o],n); put("OrShare"+OR[o],"%.0f"%(100*n/gen))
for t,n in q(f"select type,count(*) from {G} group by 1"): put("Type"+t.capitalize(),n)
for f,n,y in q(f"select family,count(*),count(*) filter(where type='noul' and label='yes') from {RE} group by 1"): put("Real"+{"real_nonprofit_return_error":"Nonprofit","real_balance_sheet_mismatch":"Balance","real_filing_error_term":"Term","real_cfr_amendment_error":"Cfr"}[f],n); put("RealOk"+f.split("_")[1].capitalize(),y)
put("RealCorrect",q(f"select count(*) from {RE} where type='noul' and label='yes'")[0][0]); put("SignFlips",q(f"select count(*) from {RE} where family='real_filing_error_term' and json_extract_string(evidence,'$.cause')='sign_flip'")[0][0])
L=dict(q(f"select label,count(*) from '{REL}/items/train/part-0.parquet' where family='fund_holding_asset_class' group by 1")); put("FundLoans",L["loan"]); put("FundTrain",sum(L.values()))
put("StateMedian",int(q(f"select median(length(state)) from {A}")[0][0])); put("StatePninetyfive",int(q(f"select quantile_cont(length(state),.95) from {A}")[0][0]))
FI={r["family"]:r for r in map(json.loads,open(REL+"/index/families.jsonl"))}; ndup=0
OLD=OLD+"/data/release"; put("Removed",sum(q(f"select count(*) from '{OLD}/items/{s}/part-0.parquet'")[0][0]-q(f"select count(*) from '{REL}/items/{s}/part-0.parquet'")[0][0] for s in ("train","validation"))); put("OldTotal",q(f"select count(*) from '{OLD}/items/*/part-0.parquet'")[0][0]+real)
put("OldFundTrain",q(f"select count(*) from '{OLD}/items/train/part-0.parquet' where family='fund_holding_asset_class'")[0][0]); put("OldFundLoans",q(f"select count(*) from '{OLD}/items/train/part-0.parquet' where family='fund_holding_asset_class' and label='loan'")[0][0])
# --- shared filings in version 0.1.0, any kind of training item; matched-size classifier; thresholds; regulation errors
X="regexp_extract(source_id,'\\d{10}-\\d{2}-\\d{6}')"
ov=q(f"with a as (select distinct {X} k from '{OLD}/items/train/part-0.parquet' where {X}<>'') select family,count(*),count(*) filter(where {X} in (select k from a)) c from '{OLD}/items/test/part-0.parquet' group by 1 having c>0 order by c/count(*) desc"); print(ov)
put("OverlapKinds",len(ov)); put("OverlapMost",sum(2*c>n for _,n,c in ov)); put("OverlapItems",sum(c for *_,c in ov)); [put("Ov"+k,"%.0f"%(100*c/n)) for f,n,c in ov for g_,k in (("fund_holding_asset_class","Fund"),("bdc_loan_marked_below_90","Bdc")) if f==g_]
for l_ in open("ledger/leak_control.txt"):
    z=re.match(r"(\w+) .*disjoint ([.\d]+) .*train ([.\d]+)",l_); k={"fund":"Fund","bdc_":"Bdc","mone":"Money","clai":"Claim"}[l_[:4]]; put("Lk%sNew"%k,pc(float(z[2]))); put("Lk%sOld"%k,pc(float(z[3])))
th=[float(x) for x in re.findall(r"exceed5% ([.\d]+)",open("ledger/thresh.txt").read())]; put("ThLow","%.0f"%(100*min(th))); put("ThHigh","%.0f"%(100*max(th)))
put("CfrFixed",q(f"select count(*) from {RE} where family='real_cfr_amendment_error' and label='no' and json_extract_string(evidence,'$.fixed_on') is not null and json_extract_string(evidence,'$.fixed_on')<>''")[0][0]); put("CfrLive",q(f"select count(*) from {RE} where family='real_cfr_amendment_error' and label='no' and json_extract_string(evidence,'$.still_live')='true'")[0][0])
# --- leaderboard
ev,R=leaderboard(); ids=sorted(ev); D=answers(ONESTEP,test_ids()); R["luna-decisions"]={i:D[i] for i in ids}; put("Eval",len(ids))
g=np.unique([ev[i]["group"] for i in ids],return_inverse=True)[1]; K=rng.integers(0,g.max()+1,(4000,g.max()+1)); nb=np.bincount(g)
def ci(d): s=np.bincount(g,d); return np.percentile(s[K].sum(1)/nb[K].sum(1),[2.5,97.5])
NAME={"claude-sonnet-5.6-thinking":"Claude Sonnet 5.6, thinking","gpt-6.2-sol-reasoning-high":"GPT-6.2 Sol, reasoning high","gpt-6.2-sol-reasoning-medium":"GPT-6.2 Sol, reasoning medium","gpt-6-luna-reasoning":"GPT-6 Luna, reasoning","claude-haiku-5.5-thinking":"Claude Haiku 5.5, thinking","jev-1.16.0":"Jev 1.16","gpt-6-luna-no-reasoning":"GPT-6 Luna, reasoning off","gemini-3.5-flash-lite-minimal":"Gemini 3.5 Flash-Lite, minimal","jev-1.14.0":"Jev 1.14","claude-haiku-5.5-no-thinking":"Claude Haiku 5.5, thinking off","jev-1.13.0":"Jev 1.13","grok-4.3-no-reasoning":"Grok 4.3, reasoning off","luna-decisions":"GPT-6 Luna, Decisions API","nemotron-3.5-decision-8b":"Nemotron 3.5 Decision 8B","d3-flash":"d3-flash","kev-4b":"Kev 4B","laya":"Laya"}
KIND=lambda m:"open" if m in OPEN else "one" if m.startswith("jev") or m=="luna-decisions" else "slow" if m.endswith(("thinking","reasoning","high","medium")) and "-no-" not in m else "off"
acc={m:np.array([ok(R[m][i]) for i in ids],float) for m in R}; cost={}
for m in R:
    if m in OPEN: continue
    p=LEADER.get(m,(.1,0)); cost[m]=np.array([(R[m][i].get("tin",0)*p[0]+R[m][i].get("tout",0)*p[1])/1e3 for i in ids])
def ece(m):
    c=np.array([conf(R[m][i],False) if "probs" in R[m][i] else 0 for i in ids]); b=np.minimum((c*10).astype(int),9); k=np.array(["probs" in R[m][i] for i in ids]); return sum(abs((c[k&(b==z)]-acc[m][k&(b==z)]).sum()) for z in range(10))/k.sum()
med={r["model"].replace(" (","-").replace(", ","-").replace(")","").replace(" ","-"):r["median_ms"] for r in map(json.loads,open(REL+"/index/leaderboard.jsonl"))}
med["luna-decisions"]=float(np.median([R["luna-decisions"][i]["ms"] for i in ids if "ms" in R["luna-decisions"][i]])); rows=[]
HEAD={"slow":"Chat models, reasoning on","one":"One-step decision models, hosted","off":"Chat models, reasoning off or minimal","open":"One-step decision models, open weights"}
for k in ("slow","one","off","open"):
    rows+=[r"\addlinespace[2pt]\multicolumn{6}{l}{\textit{%s}} \\"%HEAD[k]]
    for m in sorted([m for m in R if KIND(m)==k],key=lambda m:-acc[m].mean()):
        a=acc[m].mean(); lo,hi=ci(acc[m]); f=sum("probs" not in R[m][i] for i in ids); rows.append([NAME[m]+(r"$^{a}$" if m=="luna-decisions" else r"$^{b}$" if m=="jev-1.16.0" else ""),pc(a),"%s--%s"%(pc(lo),pc(hi)),"%.3f"%ece(m),"%.3f"%cost[m].mean() if m in cost else "--",("%.0f"%med[m]+(r"$^{c}$" if "claude" in m else "")) if m in med else "--"])
        t="".join(w.capitalize() for w in re.sub(r"\d"," ",m).replace("."," ").replace("-"," ").split()); 
table("leaderboard",rows)
for k,m in dict(Sonnet="claude-sonnet-5.6-thinking",SolHigh="gpt-6.2-sol-reasoning-high",SolMed="gpt-6.2-sol-reasoning-medium",LunaOn="gpt-6-luna-reasoning",HaikuOn="claude-haiku-5.5-thinking",Jev="jev-1.16.0",LunaDec="luna-decisions",LunaOff="gpt-6-luna-no-reasoning",HaikuOff="claude-haiku-5.5-no-thinking",Nemotron="nemotron-3.5-decision-8b",JevFourteen="jev-1.14.0").items(): put("Acc"+k,pc(acc[m].mean())); put("Ece"+k,"%.3f"%ece(m)); put("Cost"+k,"%.3f"%cost[m].mean() if m in cost else "n/a")
put("RefusalsEval",sum("probs" not in D[i] for i in ids)); put("EceMin","%.3f"%min(ece(m) for m in R)); put("EceMax","%.3f"%max(ece(m) for m in R)); put("Setups",len(R)-4); put("SolShort",pc(np.mean([R["gpt-6.2-sol-reasoning-medium"][i].get("tout",0)<=25 for i in ids]),0))
# --- the comparison sets
W=wide(); h,H,l,Lu,J=(W[k] for k in ("claude-haiku-5.5-no-thinking","claude-haiku-5.5-thinking","gpt-6-luna-no-reasoning","gpt-6-luna-reasoning","jev-1.16.0")); fam=collections.defaultdict(list); [fam[H[i]["family"]].append(i) for i in sorted(H)]; put("Wide",len(H)); put("Refusals",sum("probs" not in D[i] for i in H))
M={}; P={}; Pd={}
for f,I in fam.items():
    a={k:np.array([ok(X[i]) for i in I],float) for k,X in dict(h=h,H=H,l=l,L=Lu,D=D,J=J).items()}; off=(a["h"]+a["l"])/2; on=(a["H"]+a["L"])/2
    M[f]=dict(off=off.mean(),on=on.mean(),one=a["D"].mean(),jev=a["J"].mean(),lon=a["L"].mean(),loff=a["l"].mean(),n=len(I)); P[f]=flip(on-off,None,by=False)
Q=bh(P); C=json.load(open("ledger/baselines_fair.json"))["families"]
for f,m in M.items():
    x=FI[f]; assert abs(x["accuracy_reasoning_off"]-m["off"])<1e-3 and abs(x["accuracy_reasoning_on"]-m["on"])<1e-3 and x["items_compared"]==m["n"],f
    d=m["on"]-m["off"]; m["v"]="reasoning pays" if d>=.1-1e-9 and Q[f]<.05 else "reasoning hurts" if d<=-.1+1e-9 and Q[f]<.05 else "fast is enough" if m["off"]>=.9-1e-9 else "hard for both" if m["on"]<.75-1e-9 else "no clear gap"
mism=[f for f in M if M[f]["v"]!=FI[f]["verdict"]]; print("verdicts that differ from the release:",mism); assert not mism
vc=collections.Counter(m["v"] for m in M.values()); put("Pays",vc["reasoning pays"]);put("FastEnough",vc["fast is enough"]);put("Hard",vc["hard for both"]);put("NoGap",vc["no clear gap"]); pays=[f for f in M if M[f]["v"]=="reasoning pays"]
mac=lambda k,F=None:np.mean([M[f][k] for f in (F or M)])
for k,n in dict(off="Off",on="On",one="One",jev="Jev",lon="LunaOn",loff="LunaOff").items(): put("Mac"+n,pc(mac(k))); put("Pay"+n,pc(mac(k,pays))); put("PayNinety"+n,sum(M[f][k]>=.9-1e-9 for f in pays))
rows=[]
for d,lab in (("read","Read"),("classify","Classify"),("match","Match"),("verify","Verify"),("compute","Compute"),("forecast","Forecast")):
    F=[f for f in M if FI[f]["demand"]==d]; rows.append([lab,len(F)]+[pc(mac(k,F)) for k in ("off","on","one","jev")]+[sum(f in pays for f in F)]); put("D"+lab+"N",len(F)); put("D"+lab+"Off",pc(mac("off",F))); put("D"+lab+"On",pc(mac("on",F))); put("D"+lab+"Pays",sum(f in pays for f in F))
table("demand",rows+[r"\midrule",["All kinds",len(M)]+[pc(mac(k)) for k in ("off","on","one","jev")]+[len(pays)]])
put("KindsFull",sum(m["n"]==150 for m in M.values())); put("KindsSmall",", ".join(str(m["n"]) for m in M.values() if m["n"]!=150))
put("BelowSeventyFive",sum(m["on"]<.75-1e-9 for m in M.values()))
n_=lambda v:f"{v:,}"
def flip(s):
    s=json.loads(s); g=lambda x:(1 if x["sign"]=="+" else -1)*(x["value"] or 0); z=sum(map(g,s["terms"])); f=[x["role"] for x in s["terms"] if abs(z-2*g(x))<=s["rounding_tolerance"]]; return f[0] if len(f)==1 else None
FT={i:(flip(s),l) for i,s,l in q(f"select id,state,label from {RE} where family='real_filing_error_term'")}; fc=[FT[i] for i in fam["real_filing_error_term"]]; assert len(fc)==150
put("FlipAns",n_(sum(a is not None for a,_ in FT.values()))); put("FlipRight",n_(sum(a==l for a,l in FT.values()))); put("FlipComp",pc(sum(a==l for a,l in fc)/len(fc),0)); put("TermJev",pc(M["real_filing_error_term"]["jev"],0)); put("TermOn",pc(M["real_filing_error_term"]["on"],0))
put("Recast",q(f"select count(*) from {RE} where family='real_filing_error_term' and json_extract_string(evidence,'$.other_figures_changed')='many'")[0][0])
put("TermFilings",q(f"select count(distinct source_id) from {RE} where family='real_filing_error_term'")[0][0])
sq=lambda s:re.sub(r"\s+"," ",s).strip(); ST={i:(s,l) for i,s,l in q(f"select id,state,label from {G} where split='test' and family like 'claim_vs_%'")}; rows=[]
for f in sorted(f for f in M if f.startswith("claim_vs_")):
    z=[(sq(ST[i][0].split("STATEMENT")[-1]) in sq(ST[i][0].rsplit("STATEMENT",1)[0]))==(ST[i][1]=="yes") for i in fam[f]]; rows.append([tt_(f),pc(np.mean(z),0),pc(C[f]["base"],0) if f in C else "--",pc(M[f]["off"],0),pc(M[f]["on"],0),pc(M[f]["jev"],0)]); f=="claim_vs_regulation" and (put("LitReg",pc(np.mean(z),0)),put("ClfReg",pc(C[f]["base"],0)))
table("literal",rows)
mj=[(max(n),sum(n)) for n in (list(collections.Counter(l for _,l in v).values()) for v in ({f:[(0,x) for (x,) in q(f"select label from {G} where split='test' and family='{f}'")] for f in ("treasury_security_type","disaster_federal_share")}).values())]; put("MajTreasury",pc(mj[0][0]/mj[0][1],0)); put("MajDisaster",pc(mj[1][0]/mj[1][1],0))
# --- clustered counts, written by clusters.py (links through all test items of the kind)
c=open("ledger/clusters.txt").read().split("links through all test items")[1]; cl={}
for a,b in (("Rthree","R3 on"),("Rfour","R4 Luna on"),("RfourTie","R4 with"),("RJev","Chat reasoning"),("Rfive","R5 class")):
    z=re.search(re.escape(b)+r".*?: (\d+) ahead (\d+) behind \| any size: (\d+) ahead (\d+) behind",c); put(a+"Big",z[1]); put(a+"Up",z[3]); put(a+"Down",z[4])
put("BaseKinds",len(C)); put("BaseBoth",sum(x["base"]>=max(x["haiku"],x["luna"]) for x in C.values()))
# --- routing, thresholds, repeat runs (appendix)
j=np.array([conf(R["jev-1.16.0"][i],False) for i in ids]); o=np.argsort(j,kind="stable"); rows=[]
for up in ("gpt-6-luna-reasoning","gpt-6.2-sol-reasoning-medium","claude-sonnet-5.6-thinking"):
    for sh in (.1,.3,.5):
        k=np.zeros(len(ids),bool); k[o[:round(sh*len(ids))]]=True; a=np.where(k,acc[up],acc["jev-1.16.0"]); rn=(1-sh)*acc["jev-1.16.0"].mean()+sh*acc[up].mean(); rows.append([NAME[up],"%.0f"%(100*sh),pc(a.mean()),pc(rn),"%.3f"%(cost["jev-1.16.0"]+k*cost[up]).mean(),"%.3f"%(2*cost["jev-1.16.0"]+k*cost[up]).mean()])
    rows.append([NAME[up]+" alone","100",pc(acc[up].mean()),"--","%.3f"%cost[up].mean(),"--"]); rows.append(r"\addlinespace")
table("routing",rows[:-1]); rows=[]
for m in W:
    s=[i for i in ids if i in W[m] and "answer" in W[m][i] and "answer" in R[m][i]]; ch=sum(W[m][i]["answer"]!=R[m][i]["answer"] for i in s); rows.append([NAME[m],len(s),ch,pc(ch/len(s)),pc(np.mean([ok(R[m][i]) for i in s])),pc(np.mean([ok(W[m][i]) for i in s]))])
table("repeat",rows); put("RepLow",min((r[3] for r in rows),key=float)); put("RepHigh",max((r[3] for r in rows),key=float)); mv=max(abs(np.mean([ok(R[m][i]) for i in ids])-np.mean([ok(W[m][i]) for i in ids])) for m in W); print("largest move",mv); put("RepMove","%.1f"%(math.ceil(1000*mv-1e-9)/10))
# --- appendix lists
VS={"reasoning pays":"pays","fast is enough":"fast","hard for both":"hard","no clear gap":"--"}
tt=lambda f:r"\texttt{%s}"%esc(f).replace(r"\_",r"\_\allowbreak "); rows=[]
for f in sorted(M,key=lambda f:(FI[f]["demand"],f)): m=M[f]; x=FI[f]; rows.append([tt(f),x["demand"],{"publisher_field":"P","injected_error":"C","arithmetic":"A","later_record":"L"}[x["label_origin"]],"{:,}".format(x["train"]) if x["config"]=="items" else "--","{:,}".format(x["test"]),pc(m["off"],0),pc(m["on"],0),pc(m["one"],0),pc(m["jev"],0),pc(C[f]["base"],0) if f in C else "--",VS[m["v"]]])
table("kinds",rows)
lic=json.load(open(BENCH+"/instinctbench/licences.json")); assert set(src)<=set(lic),set(src)-set(lic); cnt=collections.Counter(s for f in FI for s in FI[f]["sources"]); table("sources",[[esc(lic[s][0]),r"\texttt{%s}"%esc(s),cnt[s],esc(lic[s][1])] for s in src])
# --- figure
import matplotlib; matplotlib.use("pdf"); import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["Helvetica","Arial"],"font.size":7.5,"pdf.fonttype":42,"axes.linewidth":.6})
F=sorted(pays,key=lambda f:M[f]["on"]-M[f]["off"]); y=np.arange(len(F)); fig,ax=plt.subplots(figsize=(5.6,5.3)); ink,mut="#191919","#666666"
ax.hlines(y,[100*M[f]["off"] for f in F],[100*M[f]["on"] for f in F],color="#cfcfcf",lw=2,zorder=1)
for k,lab,mk,fc,ec in (("off","Chat models, reasoning off","o","white",mut),("on","Chat models, reasoning on","o",mut,mut),("jev","Jev 1.16, one step","D","#257de0","white"),("one","GPT-6 Luna, one step","^","#f47230","white")): ax.scatter([100*M[f][k] for f in F],y,s=26,marker=mk,facecolor=fc,edgecolor=ec,linewidth=.9 if fc=="white" else .6,label=lab,zorder=3)
ax.set_yticks(y,[f.replace("_"," ") for f in F],color=ink); ax.set_xlabel("Accuracy on up to 150 items (%)",color=ink); ax.set_xlim(0,102); ax.set_ylim(-.7,len(F)-.3); ax.grid(axis="x",color="#e8e8e8",lw=.6); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in ("top","right","left")]; ax.tick_params(length=0)
ax.legend(loc="lower center",bbox_to_anchor=(.38,1.0),ncol=2,frameon=False,handletextpad=.3,columnspacing=1.4); fig.savefig("tex/figures/pays.pdf",bbox_inches="tight",metadata={"CreationDate":None}); os.environ.get("PNG") and fig.savefig(os.environ["PNG"],dpi=150,bbox_inches="tight")
def clean(ax,g="both"): ax.grid(axis=g,color="#e8e8e8",lw=.6); ax.set_axisbelow(True); [ax.spines[s].set_visible(False) for s in ("top","right","left")]; ax.tick_params(length=0)
def save(fig,name): fig.savefig("tex/figures/%s.pdf"%name,bbox_inches="tight",metadata={"CreationDate":None}); plt.close(fig)
GS={"slow":("Chat models, reasoning on","o",mut,mut),"off":("Chat models, reasoning off or minimal","o","white",mut),"one":("One-step decision models","D","#257de0","white")}
# accuracy against cost, hosted setups; same values as the leaderboard table
SH={"claude-sonnet-5.6-thinking":("Sonnet 5.6",0,7,"center"),"gpt-6.2-sol-reasoning-high":("GPT-6.2 Sol, high",2,-12,"center"),"gpt-6.2-sol-reasoning-medium":("GPT-6.2 Sol, medium",-6,3,"right"),"gpt-6-luna-reasoning":("GPT-6 Luna",-7,-2.5,"right"),"claude-haiku-5.5-thinking":("Haiku 5.5",7,-2.5,"left"),"jev-1.16.0":("Jev 1.16",7,-2.5,"left"),"jev-1.14.0":("Jev 1.14",-7,-2.5,"right"),"jev-1.13.0":("Jev 1.13",-7,-2.5,"right"),"gpt-6-luna-no-reasoning":("GPT-6 Luna",5,4,"left"),"luna-decisions":("GPT-6 Luna, one step",-1,7,"right"),"gemini-3.5-flash-lite-minimal":("Gemini 3.5 Flash-Lite",7,-2.5,"left"),"claude-haiku-5.5-no-thinking":("Haiku 5.5",7,-2.5,"left"),"grok-4.3-no-reasoning":("Grok 4.3",7,-2.5,"left")}
assert set(SH)==set(cost); fig,ax=plt.subplots(figsize=(5.6,2.9))
for k,(lab,mk,fc,ec) in GS.items(): z=[m for m in cost if KIND(m)==k]; ax.scatter([cost[m].mean() for m in z],[100*acc[m].mean() for m in z],s=34,marker=mk,facecolor=fc,edgecolor=ec,linewidth=.9,label=lab,zorder=3)
for m,(n,dx,dy,ha) in SH.items(): ax.annotate(n,(cost[m].mean(),100*acc[m].mean()),(dx,dy),textcoords="offset points",ha=ha,color=ink,fontsize=7)
ax.set_xscale("log"); ax.set_xlim(.0055,5); ax.set_xticks([.01,.1,1],["0.01","0.10","1.00"]); ax.minorticks_off(); ax.set_ylim(74,95); ax.set_yticks([75,80,85,90,95]); ax.set_xlabel("US dollars per 1,000 decisions (log scale)",color=ink); ax.set_ylabel("Accuracy (%)",color=ink); clean(ax)
ax.legend(loc="lower center",bbox_to_anchor=(.5,1.0),ncol=3,frameon=False,handletextpad=.2,columnspacing=1.2); save(fig,"cost")
# every kind, reasoning off against on
fig,ax=plt.subplots(figsize=(3.9,3.7)); ax.plot([20,100],[20,100],color="#999999",lw=.8,ls=(0,(4,3)),zorder=1)
for v,lab,mk,fc,ec in (("no clear gap","No clear gap","s","#bdbdbd","white"),("hard for both","Hard for both","^","#f47230","white"),("fast is enough","Fast is enough","o","white",mut),("reasoning pays","Reasoning pays","D","#257de0","white")): z=[f for f in M if M[f]["v"]==v]; ax.scatter([100*M[f]["off"] for f in z],[100*M[f]["on"] for f in z],s=26,marker=mk,facecolor=fc,edgecolor=ec,linewidth=.7,label="%s (%d)"%(lab,len(z)),zorder=3,clip_on=False)
ax.set_xlim(20,100.5); ax.set_ylim(40,100.5); ax.text(44,41.5,"no difference",color=mut,fontsize=7); ax.set_xlabel("Accuracy, reasoning off (%)",color=ink); ax.set_ylabel("Accuracy, reasoning on (%)",color=ink); clean(ax)
ax.legend(loc="lower center",bbox_to_anchor=(.45,1.02),ncol=2,frameon=False,handletextpad=.2,columnspacing=1.2); save(fig,"kinds")
# calibration by bin (left) and deferral by confidence (right)
fig,(ax,bx)=plt.subplots(1,2,figsize=(6.3,2.75),gridspec_kw={"wspace":.3}); ax.plot([0,100],[0,100],color="#999999",lw=.8,ls=(0,(4,3)),zorder=1); MINB=30
for m,lab,mk,cl in (("jev-1.16.0","Jev 1.16","D","#257de0"),("luna-decisions","GPT-6 Luna, Decisions API","^","#f47230"),("claude-haiku-5.5-no-thinking","Haiku 5.5, thinking off","o",mut)):
    k=np.array(["probs" in R[m][i] for i in ids]); c=np.array([conf(R[m][i],False) if "probs" in R[m][i] else 0 for i in ids])[k]; a=acc[m][k]; b=np.minimum((c*10).astype(int),9); Z=[z for z in range(10) if (b==z).sum()>=MINB]; print("bins",m,[(z,int((b==z).sum()),round(c[b==z].mean(),3),round(a[b==z].mean(),3)) for z in Z],"left out",int(sum((b==z).sum() for z in range(10) if z not in Z)))
    ax.plot([100*c[b==z].mean() for z in Z],[100*a[b==z].mean() for z in Z],color=cl,lw=1.3,marker=mk,ms=4.5,mec="white",mew=.5,label=lab,zorder=3)
ax.set_xlim(0,101); ax.set_ylim(20,101); ax.set_xlabel("Probability given to the answer (%)",color=ink); ax.set_ylabel("Share right (%)",color=ink); clean(ax); ax.legend(loc="lower center",bbox_to_anchor=(.5,1.0),ncol=1,frameon=False,fontsize=7,handletextpad=.4)
s=np.linspace(0,1,101)
for up,lab,cl in (("claude-sonnet-5.6-thinking","Sent to Claude Sonnet 5.6, thinking","#191919"),("gpt-6-luna-reasoning","Sent to GPT-6 Luna, reasoning","#f47230")):
    cum=np.concatenate([[0],np.cumsum((acc[up]-acc["jev-1.16.0"])[o])]); y_=[100*(acc["jev-1.16.0"].mean()+cum[round(x*len(ids))]/len(ids)) for x in s]; bx.plot(100*s,y_,color=cl,lw=1.5,label=lab); bx.plot([0,100],[y_[0],y_[-1]],color=cl,lw=.8,ls=(0,(4,3)))
bx.set_xlim(0,100); bx.set_ylim(85,94); bx.set_xlabel("Share of answers sent on (%)",color=ink); bx.set_ylabel("Accuracy (%)",color=ink); clean(bx); bx.legend(loc="lower center",bbox_to_anchor=(.5,1.0),ncol=1,frameon=False,fontsize=7); save(fig,"probs")
# four example items, one per label origin, copied from the released leaderboard file
rows=[]; tl=lambda s:esc(s).replace("\n",r"\newline ")
for i,lab in (("insider_transaction_code-42cdfdd5cbc3","Publisher's field"),("fund_fee_table_check-22f133d558e1","Changed value"),("loan_within_conforming_limit-7f95a2da97cb","Arithmetic"),("proxy_vote_cast-8829aae0f298","Later record")):
    e=ev[i]; assert OR[e["label_origin"]]=={"P":"Publisher","C":"Injected","A":"Arithmetic","L":"Later"}[lab[0]]; op=json.loads(e["options"]); rows.append([lab,tl(e["state"]),tl(e["question"]),r"\texttt{%s}: %s"%(esc(e["label"]),tl(op[e["label"]])),len(op)])
table("examples",[" & ".join(map(str,r))+(r" \\ \addlinespace" if r is not rows[-1] else r" \\") for r in rows])
open("tex/numbers.tex","w").write("% written by analysis/make_paper.py, do not edit\n"+"".join("\\newcommand{\\n%s}{%s}\n"%(k,v) for k,v in sorted(N.items()))); json.dump(N,open("ledger/numbers.json","w"),indent=1,sort_keys=True); print(len(N),"numbers")
