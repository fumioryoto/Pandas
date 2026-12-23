from pathlib import Path
from textwrap import dedent
import nbformat as nb
from nbformat.v4 import new_code_cell as code, new_markdown_cell as md, new_notebook
meta = {"kernelspec": {"display_name":"Python 3 (ipykernel)", "language":"python","name":"python3"}}
units = []
def clean(text):
    return dedent(text).strip().replace("~","'") if False else dedent(text).strip().replace("§", chr(96))
def M(s,which=None):
    for key,cells in pair.items():
        if which is None or which==key:
            cells.append(md(clean(s)))
def C(s, which=None, hidden=False):
    for key,cells in pair.items():
        if which is None or which==key:
            cells.append(code(clean(s), metadata={"jupyter":{"source_hidden":True}} if hidden else {}))
def begin(slug,title,time,goal,setup=""):
    global pair,num,ex
    num=len(units)+1
    ex=0
    pair={"lessons":[],"solutions":[]}
    units.append((f"{num:02}_{slug}.ipynb",title,time,goal,pair))
    for key in pair:
        label="Worked solution" if key=="solutions" else "Practice"
        M(f"[Course map](../START_HERE.ipynb)  /  {label}  /  {time} min\n\n# {num:02}   {title}\n\n{goal}",key)
    M("Run the setup once with **Shift + Enter**. It locates the lab files and loads the tools. You can start any lesson in a fresh kernel.")
    C('''import pandas as pd
from pathlib import Path
import sys

ROOT = Path.cwd()
if not (ROOT / "tools" / "lab_support.py").exists():
    ROOT = ROOT.parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "tools"))
from lab_support import check
'''+setup)
def example(text,src):
    M(text)
    C(src)
def Q(name,task,answer,expected,hint,why,starter=None):
    global ex
    ex+=1
    M(f"### {num}.{ex}   Your turn\n\n{task}\n\nSave your result in §{name}§. Run your code and the check just below it.")
    M(f"<details><summary>Hint</summary>\n\n{hint}\n\n</details>","lessons")
    C((starter or f"{name} = None")+f"\n{name}","lessons")
    C(clean(answer)+f"\n{name}","solutions")
    C(f"check({name}, {expected}, {clean(hint)!r})",hidden=True)
    M("**Why it works**  "+why,"solutions")
def end(recap,challenge):
    M(f"## Before moving on\n\n{recap}\n\n**Try without a recipe**  {challenge}\n\nWrite an observation in your own words in the cell below.")
    C("# My observation")
orders='orders = pd.read_csv(DATA / "orders.csv", dtype={"customer_id": "string"})'
paid=orders+'''
paid = orders.loc[orders["status"] == "Paid"].copy()
paid["revenue"] = paid["qty"] * paid["unit_price"]'''
products='\nproducts = pd.read_csv(DATA / "products.csv")'
sales='sales = DATA / "large" / "sales_12003.csv"'


begin("first_table","Build your first table",25,"A stationery shop has three orders. How many pieces did it sell? Follow a Python dictionary from raw lists to a table you can question.")
example("""## One list per column

§import pandas as pd§ in the setup gives the library a short name. Here the dictionary keys become column headings. Read across a row to see one purchase. Each list must have the same length.

Click inside this cell and press **Shift + Enter**. Jupyter shows the last expression in the cell. Try predicting the number of rows first.""",'''
items = {
    "product": ["Pen", "Notebook", "Ruler"],
    "qty": [2, 3, 1],
    "unit_price": [15, 80, 35]
}
cart = pd.DataFrame(items)
cart''')
example("""The bold numbers on the left are the **index**, labels pandas uses to identify rows. They begin at zero here. The index is separate from the three data columns.

## A table and a column
A **DataFrame** is the whole two-dimensional table. A **Series** is a one-dimensional sequence with labels, such as one column. Try reading the code aloud as “get the qty column from cart”.""",'''
pieces = cart["qty"]
print(type(cart).__name__, type(pieces).__name__)
pieces''')
example("""## Ask about size
A property like §.shape§ describes the object. A method like §.head(2)§ performs an action and takes parentheses. Shape is a pair in the order (rows, columns).""",'''
print(cart.shape)
print(cart.columns.tolist())
cart.head(2)''')
example("""## One answer from many values
§sum()§ adds the values. §mean()§ divides that sum by the number of known values. What would the average mean in pieces per order?""",'''
print(pieces.sum())
print(pieces.mean())''')
M("## Practice\n\nReplace only the word §None§ with your expression. For example, §prices = cart[\"unit_price\"]§ would select the prices. If a check says “Your turn”, make sure you ran your edited cell first.")
Q("names","Select the product column as a Series.",'names = cart["product"]','pd.Series(["Pen", "Notebook", "Ruler"])',"Put the column name in quotes inside square brackets.","A single string returns one Series. A list of column names would preserve a table.")
Q("highest","Find the highest unit price.",'highest = cart["unit_price"].max()',"80","Use .max() on just the unit_price Series.","The maximum here is the price of one notebook, before multiplying by quantity.")
Q("last_two","Return the last two rows as a table. Keep their original index.",'last_two = cart.tail(2)',"cart.iloc[1:]","The counterpart of head is tail.","The labels 1 and 2 stay attached to the selected purchases.")
end("You should be able to point at a row, a column, the index and a single value. Explain why the sum of qty is 6 while the row count is 3.","Build a second table from three subjects and marks. Report the average mark. Do this in a new cell so the original checks keep working.")

begin("files","Read and inspect a CSV",30,"Inspect a shop export before trusting its columns. Learn to preserve IDs and save a smaller file.")
example("""## Peek before loading

A CSV is a text file with one record per line here. The first line names the fields. The §/§ below joins a folder path and filename. Python's §with§ closes the file after reading.""",'''
path = DATA / "orders.csv"
with path.open(encoding="utf-8") as file:
    print(file.readline().strip())
    print(file.readline().strip())''')
example("""## Check the guess

§read_csv§ guesses types unless we specify them. Compare the first customer code below with the raw line. Which representation would match a printed membership card?""",'''
preview = pd.read_csv(path, nrows=3)
preview''')
example("""The first code is §0040§. Losing the leading zeros can break a later lookup. Specify a string at read time. §info()§ prints a compact report of types and non-missing counts. Integer columns store whole numbers. Text dates still need parsing, which we do in lesson 09.""",orders+'''
orders.info()
orders.sample(3, random_state=7)''')
example("""## Decide what to count

One row here is one order for a single product. A unique key lets us count orders using rows. §nunique()§ counts distinct known values. §value_counts§ tells us how many times each status occurs. Look for unexpected spellings.""",'''
print(orders.shape, orders["order_id"].is_unique)
print(orders["customer_id"].nunique())
orders["status"].value_counts(dropna=False)''')
example("""## Save and reopen

Keep exports in §outputs§. Without §index=False§, the row labels would become another CSV field. CSV stores text, so pass the ID type again when reading.""",'''
out_file = OUT / "first_five.csv"
orders.head(5).to_csv(out_file, index=False)
reopened = pd.read_csv(out_file, dtype={"customer_id": "string"})
pd.testing.assert_frame_equal(reopened, orders.head(5))
reopened''')
Q("order_count","Get the number of orders as a single integer.",'order_count = len(orders)',"1200","Use len on the table or shape[0].","Only the first dimension counts rows.")
Q("channels","Count how many distinct sales channels appear.",'channels = orders["channel"].nunique()',"2","Use nunique on channel.","There can be many rows for each channel.")
Q("catalog","Read only the product_id and product columns from products.csv in that order.",'catalog = pd.read_csv(DATA / "products.csv", usecols=["product_id", "product"])','pd.read_csv(DATA / "products.csv")[["product_id", "product"]]','Pass usecols as a list to read_csv. The file already has these in order.',"Reading selected fields limits how much data pandas must hold.")
end("Record the row count, the meaning of a row and one choice you made about types.","Read customers.csv with four-character customer IDs. Close and reopen a CSV copy and verify the first code is still 0001.")

begin("select","Select rows and columns",35,"Find paid Web orders worth investigating. Learn how a True or False decision for each row becomes a filter.",orders)
example("""## Shape follows the brackets

A list lets you keep multiple columns and choose the order. Compare §orders["qty"].shape§ to §orders[["qty"]].shape§. The inner brackets make a Python list.""",'''
print(orders["qty"].shape, orders[["qty"]].shape)
orders[["channel", "qty"]].head()''')
example("""## Labels and positions

§iloc§ counts positions from zero. Its stop position is excluded like a Python slice. §loc§ looks up labels, and a label slice includes both ends here. Notice how setting a meaningful index changes what a label looks like.""",'''
indexed = orders.set_index("order_id")
display(indexed.iloc[0:2, 0:3])
indexed.loc["O0001":"O0002", ["date", "product_id"]]''')
example("""## Build a mask

§==§ asks a question. §=§ saves the answer. A **mask** is a Series of booleans. Only rows marked True are kept. Count matches by summing it, since True counts as 1.""",'''
is_paid = orders["status"] == "Paid"
print(is_paid.head(8))
print(is_paid.sum())
orders.loc[is_paid, ["order_id", "channel"]].head()''')
example("""## Combine decisions

Use §&§ for both conditions, §|§ for either and §~§ to reverse a condition. Put each comparison in parentheses. Python's §and§ asks for a single truth value and fails on a Series.

Sort largest quantities first. Break ties by ID so the output is reproducible. Sorting changes order while preserving labels.""",'''
web = orders.loc[is_paid & (orders["channel"] == "Web")]
web.sort_values(["qty", "order_id"], ascending=[False, True]).head(4)''')
Q("third_id","Get the third row's order_id as a string from orders.",'third_id = orders["order_id"].iloc[2]',"'O0003'","Count positions from 0.","Position 2 is the third element even when labels change.")
Q("large_store","Return all paid Store rows with at least five pieces. Keep all columns and the original order.",'large_store = orders.loc[is_paid & (orders["channel"] == "Store") & (orders["qty"] >= 5)]','orders.query("status == \'Paid\' and channel == \'Store\' and qty >= 5")',"Combine three comparisons with &. At least includes 5.","Each comparison produces one decision per row. All three must hold.")
Q("unpaid_count","Count orders with status Cancelled or Returned.",'unpaid_count = orders["status"].isin(["Cancelled", "Returned"]).sum()',"195","Use .isin with a list, then sum the mask.","Membership expresses several accepted spellings in a single test.")
end("Explain why the first row after sorting may have a label other than zero.","Find the three highest unit prices among paid Web orders, retaining order_id and unit_price. Say how you handle ties.")

begin("columns","Calculate and update columns",35,"Turn units into revenue and label large orders. Explore why pandas sometimes lines values up differently from a Python list.",orders)
example("""## Work a whole column at once

The first purchase contains six folders at 45 BDT. Predict its total. Multiplication pairs entries on matching row labels, so a single expression computes every row. This is a **vectorized** operation.""",'''
work = orders.copy()
work["gross"] = work["qty"] * work["unit_price"]
work[["qty", "unit_price", "gross"]].head()''')
example("""## Keep a rule visible

An order can have a positive price even when it never earned revenue. §where§ keeps the original amount wherever the condition is true, replacing the rest with zero. This keeps cancelled rows available for counting.""",'''
work["revenue"] = work["gross"].where(work["status"] == "Paid", 0)
work.loc[work["status"] != "Paid", ["status", "gross", "revenue"]].head()''')
example("""## Make an intentional update

Use one §.loc[rows, column]§ assignment on the table you intend to change. Avoid §work[mask]["size"] = ...§. That tries to modify an intermediate selection. Use §.copy()§ when you want a separate working table.""",'''
work["size"] = "Regular"
work.loc[work["qty"] >= 5, "size"] = "Bulk"
work["size"].value_counts()''')
example("""## Labels travel with values

Can you predict which person gets the extra 2? Pandas aligns Series on index labels. When a label has no match the result is missing. This can surprise you after sorting or filtering.""",'''
before = pd.Series([5, 10], index=["Mina", "Rafi"])
extra = pd.Series([2, 1], index=["Rafi", "Mina"])
print(before + extra)
print(before + extra.head(1))''')
Q("total","Calculate total earned revenue across all orders.",'total = work["revenue"].sum()',"229090","Sum the status-adjusted column.","The total of gross would also include cancelled and returned orders.")
Q("big","Create a boolean Series for orders earning at least 500 BDT.",'big = work["revenue"] >= 500','work["revenue"].ge(500)',"Return the comparison itself, one flag per row.","Zero-revenue purchases cannot qualify.")
Q("after_discount","Simulate a 10% discount only for Bulk orders. Return a new Series of revenue after discount, including unchanged rows.",'''after_discount = work["revenue"].astype(float)
after_discount.loc[work["size"] == "Bulk"] *= 0.9''','work["revenue"] * work["size"].map({"Bulk": 0.9, "Regular": 1.0})',"Use a float copy for fractions. Multiply qualifying values by 0.9.","Converting to float first lets the result store fractions. For real money define a rounding policy and consider storing small integer units.")
end("Explain the difference between gross and earned revenue to the shop owner.","See how many orders change value if the bulk threshold becomes six. Keep the original work table intact.")


for i,(name,title,time,goal,cells) in enumerate(units):
    for folder,material in cells.items():
        other = "solutions" if folder=="lessons" else "lessons"
        label = "Worked solution" if folder=="lessons" else "Back to practice"
        nav=f"[Course map](../START_HERE.ipynb)   ·   [{label}](../{other}/{name})"
        if i+1<len(units):
            nav+=f"   ·   [Next lesson →](../lessons/{units[i+1][0]})"
        Path(folder).mkdir(exist_ok=True)
        target=Path(folder)/name
        notebook=new_notebook(cells=material+[md(nav)],metadata=meta)
        if target.exists():
            old=nb.read(target,4)
            if [c.source for c in old.cells]==[c.source for c in notebook.cells]:
                continue
        nb.write(notebook,target)
