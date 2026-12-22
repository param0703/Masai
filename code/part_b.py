import sys
sys.path.insert(0, ".")
from part_a import clean_data
from helpers import fmt, welch_test

df, _ = clean_data()
df["cell"] = df.cluster + " | " + df.band
def summarize(key):
    t = __import__("pandas").DataFrame({"orders":df.groupby(key).delivery_min.count(), "on_time_pct":df.groupby(key).on_time.mean()*100, "mean_delivery_min":df.groupby(key).delivery_min.mean()})
    return t.sort_values("on_time_pct", ascending=True)
cells = summarize("cell"); cells = cells[cells.orders >= 150]
bands, cats, clusters = summarize("band"), summarize("category"), summarize("cluster")
for t,name in [(cells,"cell"),(bands,"band"),(cats,"category"),(clusters,"cluster")]: t.to_csv(f"outputs/part_b_{name}_table.csv",index_label=name,float_format="%.4f")
top = list(cells.index[:4]); a = df[~df.cell.isin(top[:3])].delivery_min; b = df[df.cell.isin(top[:3])].delivery_min
t1=welch_test(a,b); t2=welch_test(df[df.cluster=="Thane"].delivery_min,df[df.cluster=="Powai"].delivery_min)
items={"cells_with_150_or_more":len(cells)}
for i in range(3): items[f"bottleneck_{i+1}"]=top[i]; items[f"bottleneck_{i+1}_on_time_pct"]=cells.iloc[i].on_time_pct
items.update({"fourth_lowest_cell":top[3],"fourth_lowest_on_time_pct":cells.iloc[3].on_time_pct,"lowest_band":bands.index[0],"lowest_band_on_time_pct":bands.iloc[0].on_time_pct,"lowest_category":cats.index[0],"lowest_category_on_time_pct":cats.iloc[0].on_time_pct,"lowest_cluster":clusters.index[0],"lowest_cluster_on_time_pct":clusters.iloc[0].on_time_pct,"bottleneck_orders":int(df.cell.isin(top[:3]).sum())})
for n,res in [(1,t1),(2,t2)]:
    for key,val in zip([f"test{n}_mean_a",f"test{n}_mean_b",f"test{n}_t",f"test{n}_df",f"test{n}_p_one_tail"],res): items[key]=val
    items[f"test{n}_reject_h0"]="yes" if res[4]<.05 else "no"
with open("outputs/part_b_results.txt","w") as f:
    for k,v in items.items(): f.write(f"{k} = {fmt(v)}\n")
