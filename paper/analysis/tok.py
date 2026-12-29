from load import *; W = wide()
for m in ("jev-1.16.0","gpt-6-luna-no-reasoning"): v=[r.get("tin",0) for r in W[m].values()]; print(m,len(v),"input tokens",sum(v))
