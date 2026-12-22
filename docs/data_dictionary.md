# Data dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Order identifier | Integer ID | Order platform | Duplicate rows removed: 60 rows (`duplicate_rows`); exact copies can inflate counts. |
| orders_raw.csv | store_id | Serving store | 1–12 | Store operations | Wrong or unmapped ID could assign an order to the wrong cluster. |
| orders_raw.csv | cluster | Store cluster | Six standardized cluster names | Store operations | 17 raw spellings; normalization is required (`distinct_cluster_spellings_before`). |
| orders_raw.csv | city | City | Mumbai, Bengaluru | Regional operations | City-level averages can hide cluster and hour variation. |
| orders_raw.csv | category | Order category | Five standardized categories | Category operations | 10 raw spellings (`distinct_category_spellings_before`) split equivalent categories. |
| orders_raw.csv | order_ts | Order timestamp | YYYY-MM-DD HH:MM:SS | Order platform | Incorrect timezone or timestamp shifts hour bands. |
| orders_raw.csv | items | Item count | Whole items | Picking operations | Count may not represent item size or picking complexity. |
| orders_raw.csv | distance_km | Store-to-customer distance | km | Last-mile operations | 42 values above 10 km are planted unit-entry errors (`impossible_distance`). |
| orders_raw.csv | riders_per_open_order | Riders online per open order | Ratio | Workforce planning | Snapshot may not reflect rider availability through the whole delivery. |
| orders_raw.csv | delivery_min | Order-to-delivery time | minutes | Delivery operations | 266 blanks and 23 values above 90 (`blank_delivery_min`, `impossible_delivery`). |
