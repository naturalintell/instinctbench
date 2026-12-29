"""Did shared filings help? Same classifier and size: training items kept by the fix vs. an equal-size random draw from the old training split."""
import re, warnings, numpy as np, duckdb
from concurrent.futures import ProcessPoolExecutor
warnings.filterwarnings("ignore"); from load import OLD, REL; O=OLD+"/data/release/items"; N=REL+"/items"
from baselines_fair import nums
def one(f):
    from sklearn.feature_extraction.text import TfidfVectorizer; from sklearn.linear_model import SGDClassifier; from sklearn.ensemble import HistGradientBoostingClassifier
    g=lambda r,s: duckdb.sql(f"select state,label from '{r}/{s}/part-0.parquet' where family='{f}' order by id").fetchall()
    old,new,te=g(O,"train"),g(N,"train"),g(O,"test")[:1500]; y=np.array([r[1] for r in te]); n=min(len(new),8000); num=f=="bdc_loan_marked_below_90"
    def fit(tr):
        if num: return float(np.mean(HistGradientBoostingClassifier(max_iter=120,random_state=0).fit([nums(r[0]) for r in tr],[r[1] for r in tr]).predict([nums(r[0]) for r in te])==y))
        V=TfidfVectorizer(ngram_range=(1,2),min_df=2,sublinear_tf=True,max_features=80000); X=V.fit_transform([r[0][:3000] for r in tr]); return float(np.mean(SGDClassifier(alpha=3e-6,max_iter=30,random_state=0).fit(X,[r[1] for r in tr]).predict(V.transform([r[0][:3000] for r in te]))==y))
    pick=lambda P,s: [P[i] for i in np.random.default_rng(s).permutation(len(P))[:n]]
    return f,n,[fit(pick(new,s)) for s in range(5)],[fit(pick(old,s)) for s in range(5)]
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        for f,n,a,b in ex.map(one,["fund_holding_asset_class","bdc_loan_marked_below_90","money_fund_holding_category","claim_vs_prospectus"]): print("%-30s n %5d filing-disjoint %.3f (%.3f-%.3f) | random from old train %.3f (%.3f-%.3f)"%(f,n,np.mean(a),min(a),max(a),np.mean(b),min(b),max(b)))
