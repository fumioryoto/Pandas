# Can you do it without the example?

[Roadmap](ROADMAP.ipynb) · [Quick reference](quick_reference.md)

At the end of each stage, answer its three questions from memory. Then try the debugging exercise in a new code cell. If a question is difficult, repeat the corresponding exercise with different values the following day.

## After 01–04

1. Your file has 1,200 records and 8 fields. What are the shapes of `orders["qty"]` and `orders[["qty"]]`?
2. Why could reading customer ID 0040 as an integer cause a later join to fail?
3. What does the sum of `orders["status"] == "Paid"` count? How do you count pieces instead?

**Debug this** · The goal is paid orders with at least two pieces.

```python
orders[orders["status"] == "Paid" and orders["qty"] > 2]
```

<details><summary>Reveal the reasoning</summary>

The shapes are (1200,) and (1200, 1). Converting 0040 to the number 40 loses formatting needed for a text key. Summing the mask counts paid orders. To count paid pieces, sum qty on those selected rows.

```python
mask = (orders["status"] == "Paid") & (orders["qty"] >= 2)
orders.loc[mask]
```

Each condition is a whole Series. Combine them element by element with parentheses. An inclusive threshold needs >=.

</details>

## After 05–08

1. Should an empty city invalidate a paid order? Explain how your choice affects the total in a city report.
2. A merge takes 100 orders to 117 rows. What would you inspect before adding up amounts?
3. Why might a pivot fail even though order_id is unique?

**Debug this** · You need total pieces per sales channel for paid orders.

```python
paid.groupby("channel")["qty"].count()
```

<details><summary>Reveal the reasoning</summary>

Our policy keeps missing cities. Use an Unknown label or group with dropna=False to avoid losing their sales. Check duplicate lookup keys, unexpected many-to-many matches and blank keys. Use validate="many_to_one" for a catalog and compare row counts and revenue before and after. Several orders can occupy one product/channel cell. Aggregate first or use pivot_table with sum.

```python
paid.groupby("channel")["qty"].sum()
```

Counting nonblank quantities gives the number of rows with recorded quantities. A row for six pens contributes six pieces.

</details>

## After 09–12

1. A seven-row rolling average skips weekends because the source omits them. Does it cover exactly one week?
2. Why might a high order value be legitimate? What other columns would help investigate it?
3. In the library project, which loans belong in the denominator of the completed-loan late percentage?

**Debug this** · You want one row per date and total paid revenue. Here date is a string column and the table has a numeric index.

```python
paid.resample("D")["revenue"].sum()
```

<details><summary>Reveal the reasoning</summary>

Seven observations could span more than a calendar week. Investigate whether gaps mean closure or missing data before inserting zeros. A large purchase may contain several high-priced items. Check quantity, unit price, product and status. Only returned books belong in a rate about completed loans.

```python
dated = paid.assign(date=pd.to_datetime(paid["date"]))
dated.resample("D", on="date")["revenue"].sum()
```

The time grouper needs date-like values and a way to locate them.

</details>

## After 13–16

1. Your laptop struggles with a wide CSV and the report uses three columns. Which change would you test first?
2. A city appears in 11 batches. How do you combine its order averages correctly?
3. Can you sum distinct customer counts from different batches? Construct a tiny example.

**Debug this** · The goal is to stay within a limited memory budget.

```python
parts = list(pd.read_csv(path, chunksize=50_000))
complete = pd.concat(parts)
```

<details><summary>Reveal the reasoning</summary>

Use usecols at read time. For each city, combine sums and valid counts separately, then divide once. Customers A and B in the first batch and A and C in the second give 4 when counted separately, but only 3 unique customers.

The list retains every batch and concatenation creates a full result. Instead, keep just the running summary. For example, to count paid rows use the following loop.

```python
paid_count = 0
with pd.read_csv(path, usecols=["status"], chunksize=50_000) as reader:
    for part in reader:
        paid_count += int(part["status"].eq("Paid").sum())
```

</details>

## Your next independent analysis

Pick a small, non-sensitive file you are allowed to use, such as a personal study log with date, subject and minutes. Keep a read-only original and work on a copy. Try answering “Which subject received the most study time per active day last month?”

1. Decide what one row means, what counts as an active day and whether two sessions on one day are legitimate. Use the most recent complete month.
2. Inspect a sample, parse dates and minutes, and record invalid rows. Explain how you handled gaps.
3. Sum sessions by subject and calendar date before averaging days by subject. Show the number of active days too.
4. Verify the grand total against the valid source. Make a chart with labelled units and a title that states the period.
5. Export the summary and write three sentences covering a finding, an action and one caveat. Restart and run the notebook from the top.
6. Scale the calculation by combining batch totals for each subject and date first. Check the new result against your small reference. Consider what happens to memory as the number of distinct dates and subjects grows.

**Use an assistant as a tutor** · Ask for a tiny counterexample to your approach. Predict its output, run it and compare. If you ask for help debugging, share the smallest synthetic table that reproduces the error and explain the expected shape.
