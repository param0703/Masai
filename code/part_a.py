import sys
sys.path.insert(0, ".")
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

def clean_data():
    raw = load_csv("data/orders_raw.csv")
    raw_rows = len(raw)
    df = drop_exact_duplicates(raw)
    blank = int(df["delivery_min"].isna().sum())
    imp_d = int((df["delivery_min"] > 90).sum())
    imp_k = int((df["distance_km"] > 10).sum())
    distinct_c, distinct_cat = count_distinct(df.cluster), count_distinct(df.category)
    med_d = df.loc[df.delivery_min <= 90, "delivery_min"].median()
    med_k = df.loc[df.distance_km <= 10, "distance_km"].median()
    def norm_cluster(x):
        return {"andheri":"Andheri", "andheri w":"Andheri", "powai":"Powai", "thane":"Thane", "koramangala":"Koramangala", "kormangala":"Koramangala", "whitefield":"Whitefield", "white field":"Whitefield", "hsr":"HSR Layout", "hsr layout":"HSR Layout"}[x.strip().lower()]
    def norm_category(x): return x.strip().lower().replace(" and ", " & ").title()
    df["cluster"] = df.cluster.map(norm_cluster)
    df["category"] = df.category.map(norm_category)
    df.loc[df.delivery_min > 90, "delivery_min"] = med_d
    df.loc[df.distance_km > 10, "distance_km"] = med_k
    df = df.dropna(subset=["delivery_min"]).copy()
    df["order_date"] = pd.to_datetime(df.order_ts).dt.normalize()
    df["order_hour"] = df.order_ts.map(lambda ts: int(ts[11:13]))
    def band(hour):
        if 6 <= hour <= 10: return "Morning"
        if 11 <= hour <= 14: return "Lunch"
        if 15 <= hour <= 18: return "Afternoon"
        return "Evening"
    df["band"] = df.order_hour.map(band)
    df["on_time"] = (df.delivery_min <= 10).astype(int)
    df["on_time_strict"] = (df.delivery_min < 10).astype(int)
    df["fruits_veg"] = (df.category == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df.band == "Evening").astype(int)
    stats = {"raw_rows":raw_rows,"duplicate_rows":raw_rows-len(drop_exact_duplicates(raw)),"rows_after_dedupe":len(drop_exact_duplicates(raw)),"blank_delivery_min":blank,"impossible_delivery":imp_d,"impossible_distance":imp_k,"distinct_cluster_spellings_before":distinct_c,"distinct_category_spellings_before":distinct_cat,"distinct_cluster_after":count_distinct(df.cluster),"distinct_category_after":count_distinct(df.category),"median_valid_delivery":med_d,"median_valid_distance":med_k,"rows_clean":len(df),"distinct_order_dates":count_distinct(df.order_date),"orders_mumbai":int((df.city=="Mumbai").sum()),"orders_bengaluru":int((df.city=="Bengaluru").sum()),"on_time_pct":df.on_time.mean()*100,"on_time_pct_strict":df.on_time_strict.mean()*100,"mean_delivery_min":df.delivery_min.mean(),"median_delivery_min":df.delivery_min.median(),"fruits_veg_orders":int(df.fruits_veg.sum()),"evening_peak_orders":int(df.evening_peak.sum())}
    return df, stats

if __name__ == "__main__":
    df, s = clean_data()
    with open("outputs/part_a_results.txt","w") as f:
        for k,v in s.items(): f.write(f"{k} = {fmt(v)}\n")
    raw = load_csv("data/orders_raw.csv")
    with open("outputs/fingerprint.txt","w") as f:
        f.write(f"orders_raw.csv rows = {len(raw)}\nsum of items = {int(raw["items"].sum())}\nsum of store_id = {int(raw.store_id.sum())}\n")

