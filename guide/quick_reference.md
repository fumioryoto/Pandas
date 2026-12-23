# Pandas at your desk

[Roadmap](ROADMAP.ipynb) · [Data dictionary](../data/README.md) · [Review](review.md)

## The mental model

| Term | Meaning | Example |
|---|---|---|
| Observation | What a row represents | One order, one checkout, one city total |
| DataFrame | A table with labelled rows and columns | `orders` |
| Series | One labelled sequence of values | `orders["qty"]` |
| Index | Labels down the left | Order ID or row number |
| Scalar | A single value | `orders["qty"].max()` |
| dtype | How a column stores values | string, int64, datetime, category |
| Mask | One True or False decision per row | `orders["qty"] > 2` |
| Key | Field or fields used to identify or connect records | customer_id |
| Aggregation | Reduce many rows to a summary | Sum sales per city |
| Vectorized expression | One calculation over a column or array | `qty * price` |
| Chunk | One batch read from a larger file | 50,000 rows |
| Kernel | The running Python process holding your notebook variables | Restart to clear variables |

## A reusable starting point

Run in the lab root, lessons or solutions folder. Each line below assumes the setup has run.

```python
import pandas as pd
from pathlib import Path

root = Path.cwd()
if not (root / "data").exists():
    root = root.parent
data = root / "data"
df = pd.read_csv(data / "orders.csv", dtype={"customer_id": "string"})
paid = df.loc[df["status"] == "Paid"].copy()
paid["revenue"] = paid["qty"] * paid["unit_price"]
```

| I need to… | Expression |
|---|---|
| See rows, dimensions, types | `df.head()`, `df.shape`, `df.info()` |
| Inspect a reproducible sample | `df.sample(5, random_state=42)` |
| Check ranges | `df[["qty", "unit_price"]].describe()` |
| Count blanks and repeated IDs | `df.isna().sum()`, `df.duplicated("order_id").sum()` |
| Count each status, including missing | `df["status"].value_counts(dropna=False)` |
| Select a table with two fields | `df[["order_id", "qty"]]` |
| Return the first three rows by position | `df.iloc[:3]` |
| Select values by condition | `df.loc[df["qty"] >= 3, "order_id"]` |
| Require both conditions | `df.loc[(df["qty"] >= 3) & (df["channel"] == "Web")]` |
| Update selected rows | `df.loc[df["qty"] >= 5, "size"] = "Bulk"` |
| Clean spaces and case | `df["status"].str.strip().str.title()` |
| Parse numbers, marking failures | `pd.to_numeric(df["qty"], errors="coerce")` |
| Find the top five orders | `paid.nlargest(5, "revenue")` |
| Count paid orders by channel | `paid.groupby("channel").size()` |
| Sum paid pieces by product | `paid.groupby("product_id")["qty"].sum()` |
| Put each customer's mean on each row | `paid.groupby("customer_id")["revenue"].transform("mean")` |
| Cross-tabulate counts | `pd.crosstab(df["channel"], df["status"])` |
| Save without a row-number field | `paid.to_csv(root / "outputs" / "mine.csv", index=False)` |

## Three useful patterns

**Attach a lookup and prove it did not change the total**

```python
customers = pd.read_csv(data / "customers.csv", dtype={"customer_id": "string"})
assert customers["customer_id"].notna().all()
joined = paid.merge(customers, on="customer_id", how="left",
                    validate="many_to_one", indicator=True)
assert joined["_merge"].eq("both").all()
assert len(joined) == len(paid)
assert joined["revenue"].sum() == paid["revenue"].sum()
```

**Summarize over calendar time**

```python
dated = paid.assign(date=pd.to_datetime(paid["date"], format="%Y-%m-%d"))
daily = dated.resample("D", on="date")["revenue"].sum()
weekly_mean = daily.rolling(7).mean()
```

**Read batches and keep an exact mean**

```python
total = count = 0
with pd.read_csv(data / "orders.csv", usecols=["qty"], chunksize=250) as reader:
    for part in reader:
        total += part["qty"].sum()
        count += part["qty"].count()
mean = total / count if count else None
```

## Choose a method by what must fit in memory

| Situation | First move | Watch for |
|---|---|---|
| Unknown file | Inspect header, a sample, missing values and ranges | Later rows can violate inferred types |
| Table fits with room for intermediates | Read selected columns in pandas | A join with duplicate keys can explode in size |
| Wide table, few needed fields | CSV usecols or Parquet columns | Filtering after a full read already paid the memory cost |
| Many repeated text labels | Test category and measure memory | Unique IDs can use more memory this way |
| Too large, need a count, sum or mean | Process batches and combine partial results | Chunk means need weighting by valid counts |
| Repeated scans of typed data | Convert to Parquet and request the relevant fields | Results must still fit in RAM |
| Global sort, median, distinct count or huge join | Use a file query with DuckDB and return a small result | Some operations need significant RAM or temporary disk |

A million short numeric rows and a million long text records can differ greatly. Measure with `df.memory_usage(deep=True).sum()` in bytes. Divide by `2**20` for MiB. Track running state too. One counter per sale ID can be nearly as large as the input.

## Reading the official docs

Start with the [pandas tutorials](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html). For a function, look at parameters, return type and one example. Change one parameter on a tiny table before using it on your real file.

Use [read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html) for file options, [GroupBy](https://pandas.pydata.org/docs/user_guide/groupby.html) for summaries, [merge](https://pandas.pydata.org/docs/reference/api/pandas.merge.html) for validation and [time series](https://pandas.pydata.org/docs/user_guide/timeseries.html) for dates. For bigger files see [pandas scaling guidance](https://pandas.pydata.org/docs/user_guide/scale.html) and [DuckDB's Parquet guide](https://duckdb.org/docs/stable/data/parquet/overview.html).
