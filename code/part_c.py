import sys
sys.path.insert(0, ".")
import pandas as pd
from part_a import clean_data
from helpers import fmt, ols_report

df, a = clean_data()
pred=["items","distance_km","evening_peak","fruits_veg","riders_per_open_order"]
corr=df[pred].corr()
full,r2f,_=ols_report(df[pred],df.delivery_min)
cols=["items","distance_km","evening_peak","fruits_veg"]
model,r2,n=ols_report(df[cols],df.delivery_min)
out={"corr_riders_evening_peak":corr.loc["riders_per_open_order","evening_peak"],"corr_items_distance":corr.loc["items","distance_km"],"full_model_r2":r2f,"full_model_coef_evening_peak":full.loc["evening_peak","coef"],"full_model_coef_riders":full.loc["riders_per_open_order","coef"],"model_n":n,"model_r2":r2}
for term in ["intercept"]+cols: out[f"coef_{term}"]=model.loc[term,"coef"]; out[f"p_{term}"]=model.loc[term,"p_value"]
model.rename_axis("term").reset_index().to_csv("outputs/part_c_regression.csv",index=False,float_format="%.4f")
def predict(row): return model.loc["intercept","coef"]+sum(model.loc[k,"coef"]*row[k] for k in cols)
df["residual"]=df.apply(lambda row: row.delivery_min-predict(row),axis=1)
res=df.groupby("cluster").residual.mean().sort_values(ascending=False).rename("residual").reset_index()
res.to_csv("outputs/part_c_residual_by_cluster.csv",index=False,float_format="%.4f")
fix={"evening_peak_capacity":model.loc["evening_peak","coef"]*a["evening_peak_orders"],"fruits_veg_picking":model.loc["fruits_veg","coef"]*a["fruits_veg_orders"],"shorter_radius_0_5km":model.loc["distance_km","coef"]*.5*n}
rank=sorted(fix,key=fix.get,reverse=True)
for i,key in enumerate(rank,1): out[f"fix_rank_{i}"]=key; out[f"fix_rank_{i}_minutes_saved"]=fix[key]
flag=res[res.residual>.5].cluster.tolist()
out["clusters_flagged_residual_gt_0_5"]="; ".join(sorted(flag)) if flag else "none"
out["top_residual_cluster"]=res.iloc[0].cluster; out["top_residual_cluster_mean"]=res.iloc[0].residual
with open("outputs/part_c_results.txt","w") as f:
    for k,v in out.items(): f.write(f"{k} = {fmt(v)}\n")
