# Beginner guide: Lectures 18–21, explained from the beginning

**For every function’s purpose, input arguments, return/effects, small example, and course application, use the [function-by-function reference](FUNCTIONS_LECTURES_18_TO_21.md).**

This guide assumes the lecture concepts are new. Each chapter introduces the words before the code, uses a small example, explains the arguments, traces what happens, and connects the same pattern to the practice quiz and assignments. Matching **Start here** chapters are at the bottom of each lecture notebook. All added explanations belong after the existing course cells. Existing lecture code and your prior notes remain available.

## Before you start: how to read the code

- A **variable** is a name referring to a value or object. `df = ...` stores the result under df. A single = assigns; == compares.
- A **function** performs work when called: `len(df)` asks for a length. A **method** is a function associated with an object: `df.head()` asks this table for its first rows.
- An **argument** is a value supplied to a call. In `head(2)`, 2 tells the method how many rows to show. In `how="left"`, the argument is named explicitly to show which setting is being chosen.
- An **attribute** is information you access without calling it, such as df.shape. Parentheses usually mean “call this now,” while square brackets often select data.
- A **return value** is the result given back by a function. Save it when needed. A function can also change existing state; changing an object and returning a new object are different behaviors.
- A **string** is text in quotes. A **list** is an ordered sequence in square brackets. A **dictionary** associates keys with values in braces. A **Boolean** is True or False.
- `import pandas as pd` loads the table library and gives it a short name. `import numpy as np` similarly supplies numerical tools, including np.nan for missing numeric values and np.inf for infinity.

Read the chapters in order at first. Do not try to run every separate example as one program: each example names its own small inputs, and domain examples use their notebook's setup. The Lecture 21 requests example can contact a real service if run outside a cached setup; our verification substitutes saved/fake responses and does not establish live availability.

## Contents

1. [Lecture 18a: what merging means](#beginner-18a)
2. [Lecture 18b: what cleaning means](#beginner-18b)
3. [Lecture 18c: what recoding means](#beginner-18c)
4. [Lecture 19: what grouping and aggregation mean](#beginner-19)
5. [Lecture 20: what JSON and nested records mean](#beginner-20)
6. [Lecture 21: what APIs, clients, and caching mean](#beginner-21)

<a id="beginner-18a"></a>

## 1. Lecture 18a: what merging means

Source: [lecture_18a_merging.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18a_merging.ipynb)


### What is a table in Python?

A table stores information in rows and columns. A row describes one observation, such as a student. A column describes one kind of information, such as their name. Pandas is a Python library for working with tables. A Pandas table is called a **DataFrame**. A single selected column is usually called a **Series**.

```python
import pandas as pd

students = pd.DataFrame({
    "student_id": [1, 2, 3],
    "name": ["Ana", "Ben", "Cy"]
})
scores = pd.DataFrame({
    "student_id": [2, 3, 4],
    "score": [80, 90, 70]
})
```

Import makes the library available; `as pd` gives it a shorter name. `pd.DataFrame(...)` builds a table. The dictionary inside supplies column names and lists of values. The first entries of the lists form the first row, and so on. `students = ...` stores the resulting object under the name students. The equals sign here means assignment, not an equality test.

Students contains (1,Ana), (2,Ben), (3,Cy). Scores contains (2,80), (3,90), (4,70). We know names in one table and scores in the other. How do we connect them?

### What is a merge?

A **merge** combines information from tables by matching recorded values. Here we can match student IDs: ID 2 means Ben in the first table and score 80 in the second. That produces one combined row: (2,Ben,80).

The shared identifier used for matching is often called a **key**. Here the key column is student_id. It is not the row's display number. Ben's information is the second row of students and first row of scores; matching by ID connects them correctly anyway.

```python
left_result = pd.merge(students, scores, on="student_id", how="left")
print(left_result)
```

Read it as: “Combine students and scores, match their student_id values, keep all records from the first table, and store the combined result as left_result.”

### What do left, right, on, and how mean?

The first argument is called the **left table**; the second is called the **right table**. These are positions in the function call, not requirements about how windows appear on your screen. You can spell the inputs explicitly as `pd.merge(left=students, right=scores, ...)`.

`on="student_id"` tells Pandas which columns' VALUES must match. It does not choose which table to keep. `how="left"` tells it which records must remain when a match is absent. It does not restrict you to columns from the left table.

The left merge gives:

| student_id | name | score |
|---|---|---|
| 1 | Ana | missing |
| 2 | Ben | 80 |
| 3 | Cy | 90 |

Ana stays because she is in students, the left table. Her score is missing because ID 1 has no score record. ID 4 does not appear because it only exists in the right table. Pandas may show missing information as NaN; this does not mean a score of zero. Numeric scores may display with decimal places when a missing value changes the storage representation.

### A right merge keeps the other table's records

```python
right_result = pd.merge(students, scores, on="student_id", how="right")
print(right_result)
```

| student_id | name | score |
|---|---|---|
| 2 | Ben | 80 |
| 3 | Cy | 90 |
| 4 | missing | 70 |

Now ID 4 stays because its score is in the right table. Ana is absent because there is no score record for her. Both operations combine name and score columns; the difference is which unmatched records survive.

| how value | In this example, retained IDs | Meaning |
|---|---|---|
| left | 1,2,3 | Every record from the first table |
| right | 2,3,4 | Every record from the second table |
| inner | 2,3 | Only matching records |
| outer | 1,2,3,4 | Include records from either side |

Specify how rather than assuming the default, which is inner. “Left” is not inherently better: choose according to which observations the question says to preserve.

### Selecting columns before and after a merge

`scores["score"]` selects a single column as a Series. `scores[["student_id","score"]]` selects a list of columns as a DataFrame. The inner brackets build the list of labels; the outer brackets select that list from scores. A lookup subset must retain its matching key.

After merging, `left_result[["name","score"]]` keeps just those two columns in that order. This is how you can enforce the exact column order requested in Quiz 5 E.

The function returns a table; it does not automatically rewrite students. If you call merge and discard its return, students still has its original columns.

### Two complications, introduced with their meaning

**Repeated matches:** if the scores table has TWO rows for ID 2, Ben has two matches and appears twice. A left merge preserves left observations but can repeat them. Check that lookup IDs are unique when you expect one match. The optional `validate="many_to_one"` asks Pandas to check that each right-side key identifies at most one lookup row.

**Same column labels:** suppose both tables contain a name column with different meanings. `suffixes=("_student","_score")` distinguishes overlapping non-key columns. A suffix is text added to a column label; it does not change the data values.

Sometimes one column is insufficient to identify a record: Washington County occurs in multiple states. `on=["state","county"]` requires both state AND county to match. If corresponding key columns have different labels, left_on and right_on identify those two labels separately.

### Where the course uses this

- Lecture 18a's F1 example connects result→race by raceId, then race→circuit by circuitId.
- Assignment 8(c) connects movie descriptions with scores by title and excludes the director column.
- Quiz 5(E) attaches a state region to each county-candidate observation using state.
- Lecture 19 attaches a driver's average to each individual result using driverId.
- Lecture 21 compares a player's old/new rating using BOTH username and time_class.

**Check yourself:** why does Ana have a missing score rather than disappear in the left merge? Because how=left preserves her student record even without a match. Why can you not use student_id=1 as a row position? Because an identifier's value is not the observation's current location in a table.

---

<a id="beginner-18b"></a>

## 2. Lecture 18b: what cleaning means

Source: [lecture_18b_cleaning.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18b_cleaning.ipynb)


### Why would data need cleaning?

People and programs can record the same quantity in different ways. Twelve items might be recorded as 12 or as "twelve". A comma might appear inside "1,000". A blank might mean nobody recorded the quantity. Cleaning is deciding what those records mean and expressing them consistently.

```python
import pandas as pd
import numpy as np

stock = pd.DataFrame({
    "item": ["pens", "books", "clips", "folders"],
    "quantity": ["8", "twelve", "1,000", ""]
})
```

There are four rows, one per item. The quantity entries are strings because they are written in quotes. Even "8" is text, not the integer 8. A value looking like a number when printed does not establish its type.

### Inspect the table before correcting it

`stock.head()` displays the first five rows, or all rows if there are fewer. `stock.head(2)` asks for two rows. `stock.shape` gives (number_of_rows,number_of_columns), here (4,2). `stock.columns` gives the column labels. These last two are attributes: stored information read without call parentheses.

`stock.dtypes` shows how each column is stored. String storage can have a dedicated string dtype or an object dtype depending on the data and version. The useful question is whether quantity is stored as numeric data yet, not whether its display looks numeric.

```python
numeric_characters = stock["quantity"].str.isnumeric()
print(numeric_characters)
```

Break it apart: stock["quantity"] selects the column; `.str` supplies string operations across its entries; `.isnumeric()` runs one check on every string. The output is True,False,False,False for these four values.

**True and False are Boolean values:** yes/no answers a program can use to select observations. The check says whether a string consists of numeric characters. It does not automatically interpret English words or punctuation. The comma makes "1,000" fail. Likewise "-7" and "7.5" fail because of the minus sign and decimal point, even though a number parser may understand them.

### Choose problematic observations with query

```python
bad_rows = stock.query("quantity.str.isnumeric() == False")
bad_values = pd.unique(bad_rows["quantity"])
print(bad_values)
```

Query receives a string describing which rows to keep. Double equals, ==, compares values; a single equals sign assigns a variable in ordinary Python. Here we retain rows whose character check is false. Unique returns the different recorded values, once each, in encounter order. It does not count their frequencies.

In Quiz 5(C), add `rider_type == 'casual' and ...` so a row must satisfy both conditions. The outer quotes hold the whole query expression; the inner quotes mark casual as a text value. In a query, a column name appears directly, while @variable refers to a Python variable outside the expression.

### Replace known recorded forms

```python
stock["quantity"] = stock["quantity"].replace({
    "twelve": "12",
    "1,000": "1000",
    "": np.nan
})
```

The dictionary inside replace is a set of old→new instructions. The key "twelve" means “find entries exactly equal to this”; its value "12" means “put this there instead.” A blank becomes np.nan, a missing numeric value. It should not become zero unless you actually know there were zero folders.

Replace returns a corrected Series. Assigning it back to stock["quantity"] stores those corrections. Without the assignment, the original column is not replaced by this expression.

Quiz 5(D) supplies two parallel lists instead of a dictionary: `column.replace(corrupted,replacements)`. First old value maps to first replacement, second to second, and so on. One call handles repeated appearances too. Do not hardcode one generated set of corruptions because the setup can change.

### Convert corrected text to numbers

```python
stock["quantity"] = pd.to_numeric(stock["quantity"])
print(stock["quantity"].sum())
print(stock["quantity"].mean())
```

To_numeric parses the corrected digit strings. The quantities are now 8,12,1000,missing. Sum is 1020. The mean of the THREE observed quantities is 340, not 255: the missing folder quantity is not included as if it were zero.

By default, an unrecognized string makes conversion raise an error. `errors="coerce"` changes that policy: unrecognized strings become missing. This is useful only after deciding that losing their values is appropriate. Coercing "twelve" before replacing it would discard a quantity you know how to recover.

Here sum means total units. Len(stock) is four item records, while stock["quantity"].count() is three observed quantities. A column named quantity does not change these functions' definitions.

### Missing values, labels, and export

```python
print(stock["quantity"].isna())
renamed = stock.rename(columns={"quantity": "units"})
```

Isna returns a True/False check for missing entries. Do not compare with np.nan using ==: a missing-number marker has special comparison behavior. Rename's columns mapping changes COLUMN LABELS; replace changes CELL VALUES. Renamed has a column called units; stock retains quantity because we assigned the returned table to a different variable.

`stock.to_csv("stock_clean.csv",index=False)` writes a CSV file. The first argument is its destination; index=False means do not export row labels as an extra column. Choose an output filename deliberately: writing can overwrite a file. Read the saved table with pd.read_csv and inspect it rather than assuming CSV stores every Python dtype exactly.

**Course connection:** Assignment 8(a) asks you to inspect corrupted measurements, recover their intended values, establish numeric storage, and calculate a mean. Assignment 8(b) replaces country categories. The lecture's election exercise also removes an aggregate United States row before a state-level mean: clean numeric data can still belong to the wrong population for your statistic.

---

<a id="beginner-18c"></a>

## 3. Lecture 18c: what recoding means

Source: [lecture_18c_recoding.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18c_recoding.ipynb)


### What does recoding mean?

Recoding means expressing existing information in a different form. For example, instead of keeping only an exact score of 35, we might also describe it as Medium. This new description can make comparisons easier, but it carries less detail than the original score.

```python
import pandas as pd
import numpy as np

students = pd.DataFrame({
    "name": ["Ana", "Ben", "Cy", "Dee"],
    "score": [20, 35, 50, np.nan]
})
```

We will create a NEW column so we retain each numerical score. Our rule is Low for score<=20, Medium for 20<score<=40, and High for score>40. Dee's missing score should remain missing rather than being guessed.

### First write a function for ONE score

```python
def classify_score(score):
    if pd.isna(score):
        return None
    if score <= 20:
        return "Low"
    if score <= 40:
        return "Medium"
    return "High"
```

Def introduces a function named classify_score. Its parameter score is a temporary name for one supplied value. Indentation groups statements inside the function or an if branch. Return sends an answer back to the caller and immediately leaves the function.

For classify_score(35), the missing check is false, 35<=20 is false, then 35<=40 is true, so the function returns Medium. It never reaches the final return High.

The second numerical branch does not need to repeat score>20: scores<=20 already returned Low. The missing check comes first because otherwise a missing float could fail both comparisons and incorrectly fall into High. None is a Python value representing an absent result, not the text string "None".

### Apply that one-score function to every score

```python
students["level_apply"] = students["score"].apply(classify_score)
```

Students["score"] is the input Series. Apply calls classify_score separately for its entries and collects their returned labels into another Series. The assignment stores that result in a new column.

Pass classify_score WITHOUT parentheses here because apply needs a function to call later. By contrast, `classify_score(35)` calls it now for a specific score. A function that only prints a label does not return that label for apply to collect.

### What is a bin? What is cut?

A **bin** is an interval used as a category. Here the score boundaries are 20 and 40. Pandas cut places measurements into intervals you specify.

```python
students["level_cut"] = pd.cut(
    x=students["score"],
    bins=[-np.inf, 20, 40, np.inf],
    labels=["Low", "Medium", "High"],
    right=True
)
```

| Argument | Ordinary-language meaning |
|---|---|
| x | The measurements we want to classify |
| bins | Edges separating the intervals |
| labels | The name assigned to each interval |
| right=True | Include the right-hand endpoint of each interval |

Np.inf means positive infinity; -np.inf means negative infinity. They let the outer intervals cover every finite number without guessing the smallest/largest observed score. Four edges create three intervals, so we supply three labels in matching order.

Right=True produces (-infinity,20], (20,40], (40,infinity]. The symbol ] includes that endpoint; ( excludes that endpoint. Thus 20 is Low, 40 is Medium, and 40.1 is High. Right does not refer to the right-hand table from merging: it controls an interval endpoint here.

Our table now contains:

| name | score | level_apply | level_cut |
|---|---|---|---|
| Ana | 20 | Low | Low |
| Ben | 35 | Medium | Medium |
| Cy | 50 | High | High |
| Dee | missing | missing | missing |

Cut creates a categorical Series: values belong to a defined set of categories. Apply can produce ordinary string labels instead. Values can agree even if their storage types differ.

### What happens outside the bins?

If you instead supplied bins=[0,20,40,100], the default intervals would be (0,20], (20,40], (40,100]. Zero is excluded and values above 100 are uncovered. Such values receive missing categories rather than automatically entering the first/last group.

Optional include_lowest=True includes the first finite left edge too. It does not fix values beyond the other edges or fill missing measurements. Infinite outer bounds cover finite values but do not validate that negative scores are allowed; validation is a separate decision.

### Recoding categories with a dictionary

```python
countries = pd.Series(["USA", "ROK", "France"])
expanded = countries.replace({"USA": "United States", "ROK": "South Korea"})
```

The mapping gives an old category and a replacement. France remains unchanged because replace leaves unmatched values alone. Series.map(mapping) has a different fallback: unknown keys become missing. A custom function can instead return Other. Choose the fallback that matches the question.

### Recognize the same idea in the coursework

- Quiz 5(G) asks for Low mileage<=20, Medium<=34, High>34 using BOTH apply and cut.
- Assignment 8(d) uses wage edges 50000,100000,200000 and labels Low,Medium,High,Elite.
- The lecture recodes latitude to hemisphere and altitude to groups; the variable changes, but the interval reasoning is the same.
- Lecture 21 recodes detailed chess results into win,draw,loss. That rule uses membership in a list of draw strings instead of numeric intervals.

**Check yourself:** what should happen to a score of 40 under our rule? Medium, because the upper bound is included. What happens if you put return High inside the loop that collects output labels? You might stop processing early; return leaves the whole function. What if you overwrite score with the category labels? You lose the exact numerical scores in that column, so keep a separate result when you still need arithmetic.

---

<a id="beginner-19"></a>

## 4. Lecture 19: what grouping and aggregation mean

Source: [Lecture19.ipynb](Lecture_19_grouping_aggregating/Lecture19.ipynb)


### What problem does grouping solve?

Suppose you have several sales records from each shop. An overall total cannot tell you how each shop performed. **Grouping** means collecting observations that share a chosen value. **Aggregating** means reducing each collection to a summary such as a total or mean.

```python
import pandas as pd
import numpy as np

sales = pd.DataFrame({
    "shop": ["A", "A", "A", "B", "B"],
    "amount": [10, 30, np.nan, 5, 15]
})
groups = sales.groupby("shop")
```

Groupby receives the label of the column defining membership. The three A rows belong together; the two B rows belong together. Groups is a GroupBy object—a way to work with those collections—not yet the finished totals or means.

### Choose a measurement and an operation

```python
mean_amount = groups["amount"].mean()
total_amount = groups["amount"].sum()
```

Groups["amount"] selects the measurement within each group. Mean() requests its average. Sum() requests its total. Parentheses call the method; groups["amount"].mean without parentheses is a method you have not run.

| shop | mean amount | total amount |
|---|---|---|
| A | 20 | 40 |
| B | 10 | 20 |

For A, mean is (10+30)/2=20. Its missing amount is not treated as zero or included in the mean denominator. For B, (5+15)/2=10. Adding values and averaging them answer different questions.

### Rows, recorded values, and distinct values

Groups.size() gives three A rows and two B rows. Groups["amount"].count() gives two recorded amounts for each shop. The missing A row explains the difference. Nunique counts different recorded values, not observations or totals. If A had [10,10,30], its row count would be three but distinct amount count would be two.

Mean, sum, min, max, and std are numerical summaries. Min/max give extremes; std describes spread. The Pandas sample standard deviation uses ddof=1 by default, so a one-observation group does not have a defined sample standard deviation. The number of records and uncertainty of an estimated mean are different ideas from within-group spread.

### The result has an index

Mean_amount is a Series: one labeled numeric value per shop. The shop labels are now its INDEX, not a separate second measurement column.

```python
print(mean_amount.loc["A"])
print(mean_amount.iloc[0])
```

Loc["A"] selects by the label A. Iloc[0] selects the first position; it happens to be A in this output. Do not assume the first position always represents a particular shop after sorting or filtering.

### Several summaries with agg

```python
summary = sales.groupby("shop").agg(
    total_amount=("amount", "sum"),
    mean_amount=("amount", "mean"),
    rows=("amount", "size"),
    recorded=("amount", "count")
)
```

Agg means aggregate. Each keyword on the left names a new output column. The two-item tuple on its right means (input column, operation). For example, total_amount=("amount","sum") says: “Use the amount values, add them, and call the output total_amount.” The tuple is a pair of instructions, not two measurements to add together.

| shop | total_amount | mean_amount | rows | recorded |
|---|---|---|---|---|
| A | 40 | 20 | 3 | 2 |
| B | 20 | 10 | 2 | 2 |

Here the output is a DataFrame because there are several summaries. In simpler `series.agg(["mean","max"])`, one Series is summarized and the output's labels are statistic names. Different agg forms can have different layouts; inspect the index and columns instead of guessing.

### Use your own summary function

```python
def count_large(amounts):
    return (amounts >= 15).sum()

large_counts = sales.groupby("shop").agg(
    large_sales=("amount", count_large)
)
```

The function receives one group's entire amounts Series. The comparison makes one Boolean per measurement; True counts as 1 and False as 0 when summed. A has one sale>=15 and B has one. This time pass count_large as a function object. Do not call count_large() before Pandas supplies its input, or write an arbitrary function-name string and assume Pandas finds your local function.

Assignment 8(g) uses this pattern to count customer ratings>=4.5, while summing revenue and averaging ratings in the same agg call.

### Sorting, grouping by two columns, and chaining

`summary.sort_values("total_amount",ascending=False)` ranks the summary rows highest total first. Ascending=False means decreasing values. `.iloc[:1]` then takes the first ranked position. Groupby's own sorting of group LABELS is not a ranking by total_amount.

`df.groupby(["raceId","constructorId"])` defines one group per race/team COMBINATION. A team in two races belongs to two different groups. The resulting pair of index levels is called a MultiIndex; reset_index() can move those labels into ordinary columns when preparing a merge.

A chain such as `df.query(...).groupby(...)["points"].mean().sort_values(...)` works because the returned object from each step supports the next step. First write separate variables if the chain hides the types from you. Filtering first chooses WHICH observations contribute to a mean; filtering afterward chooses WHICH computed means to display. Those are different tasks.

### What does axis mean in the lecture's aggregation examples?

For a numeric table with two shop rows and month columns, axis=0 summarizes down the rows separately per column: totals for each month. Axis=1, or axis="columns", summarizes across columns separately per row: a summary for each shop. Say what disappears: axis=0 removes the row dimension from the calculation; axis=1 removes the column dimension. Only combine columns whose measurements make sense together.

### Why the row's meaning controls your interpretation

In Quiz 5(F), each input row describes a candidate's votes in a county. Filtering Howie Hawkins and grouping by region therefore gives an average COUNTY record per region, not an average state total. If you want state totals, sum counties by state first, then calculate a regional mean of those state totals. The extra step changes the denominator and question.

Similarly, mean(player wage/rating) and total wages/total ratings are generally different. Assignment 8 asks for the mean of individual ratios. Lecture 20's average player win percentage weights players equally; total wins/total games weights players by number of games.

Optional groupby arguments let you decide output/fallback behavior: as_index=False puts keys into ordinary columns; dropna=False includes missing group labels; observed=True includes observed categories for categorical keys. State your choice when it affects the answer, rather than relying on an installation's default.

---

<a id="beginner-20"></a>

## 5. Lecture 20: what JSON and nested records mean

Source: [Lecture20_JSON.ipynb](Lecture_20_JSON/Lecture20_JSON.ipynb)


### Why do we need JSON?

Programs need a way to exchange structured information. A table is convenient for analysis, but a person might have a varying number of games, abilities, or accounts. A format that allows lists inside records can represent that structure. **JSON** is a text format for storing and exchanging such information.

```python
import json
import pandas as pd

text = '{"name":"Ana","active":true,"scores":[80,90],"nickname":null}'
person = json.loads(text)
```

Text is a Python string containing JSON. Person is the decoded Python object. The braces inside a quoted string do not make it a dictionary until we parse the text. Parse means interpret the text according to the format's rules.

### Dictionary, key, value, and list

A **dictionary** associates labels, called keys, with values. In person, the key name has value Ana; scores has value [80,90]. Select a dictionary value using its key in square brackets:

```python
print(person["name"])
print(person["scores"])
print(person["scores"][0])
```

These produce Ana, the list [80,90], then its first number 80. A **list** is an ordered sequence. A list uses integer positions starting at zero, whereas this dictionary uses text keys. First select scores from the dictionary, THEN select position zero from the returned list.

JSON true becomes Python True; false becomes False; null becomes None. None means an absent value, not zero or the string "None". JSON objects become dictionaries and arrays become lists. A JSON document can also have a list or scalar at its top level; do not assume its root is always a dictionary.

### What the s means in loads and dumps

| Function | What you give it | What you receive |
|---|---|---|
| json.loads(text) | JSON STRING | Python data |
| json.dumps(person,indent=4) | Python data | JSON STRING |
| json.load(file) | An open file | Python data read from that file |
| json.dump(person,file,indent=4) | Python data and an open output file | Writes the JSON into the file |

The s stands for string. Loads does not open a filename; load does not parse a dictionary that is already decoded. Indent=4 adds spaces/newlines to make the output readable; it does not change the underlying information.

```python
pretty_text = json.dumps(person, indent=4)
print(pretty_text)
```

JSON uses double-quoted strings and lowercase true,false,null. Ordinary Python printed dictionary text, often using single quotes and True/None, is not automatically valid JSON. Malformed JSON raises JSONDecodeError. JSON also does not preserve every Python-specific type: for example, integer dictionary keys become strings during a round trip.

### Reading and writing a JSON file

The pattern is `with open("person.json","r",encoding="utf-8") as file:`, followed by an indented `person = json.load(file)`.

- Person.json is the file path.
- Mode r means read; w means write and can overwrite existing contents.
- Encoding tells Python how stored bytes represent text characters.
- As file gives the open file connection a name inside the block.
- With closes that connection when the block finishes, including when an error occurs. It does not erase the decoded person dictionary afterward.

File.read() returns raw text; json.load reads AND decodes JSON. To write, open in w mode and call json.dump(data,file). Dump writes as a side effect rather than returning the string.

### Nested means one container holds another

```python
archive = {
    "games": [
        {"white": {"username": "Ana", "rating": 1500},
         "black": {"username": "Ben", "rating": 1600}},
        {"white": {"username": "Cy", "rating": 1550},
         "black": {"username": "Ana", "rating": 1510}}
    ]
}
first_white = archive["games"][0]["white"]["username"]
```

Trace it: archive is a dict; games gives a list; [0] gives the first game dict; white gives a player dict; username gives the string Ana. Each bracket applies to the object produced immediately before it. Len(archive) is 1 top-level key, while len(archive["games"]) is 2 games. Keys() tells you the keys at the CURRENT dictionary level, not every key in the entire nested structure.

If a key is absent, direct indexing raises KeyError. A nonexistent list position raises IndexError. Calling a method on an absent object can give a NoneType AttributeError. Use type, keys, and small selections to locate the mistaken assumption.

### Optional information and get

```python
missing_nickname = person.get("other_nickname", "not recorded")
accuracies = {"white": 95}
black_accuracy = accuracies.get("black")
```

Get's first argument is a key; its second is the fallback when the key is absent. The default fallback is None. It does not replace a value that is ALREADY None: an existing null field is different from a missing key.

`game.get("accuracies",{}).get("white")` first uses an empty dict if the entire optional section is absent, then uses None if white is absent. This assumes any present section is a dictionary. Do not use zero as a default measurement unless zero is actually the intended meaning.

### Flatten: choose what one table row should mean

```python
rows = []
for game in archive["games"]:
    row = {
        "white_name": game["white"]["username"],
        "white_rating": game["white"]["rating"],
        "black_name": game["black"]["username"],
        "black_rating": game["black"]["rating"]
    }
    rows.append(row)
games_table = pd.DataFrame(rows)
```

Flatten means extract selected nested information into ordinary columns. Here one row means ONE GAME. Rows begins as an empty list. The loop visits each game dict. Row is one output dict with a consistent set of column labels. Append adds that dict to the list. DataFrame turns the list of row dictionaries into a table with two rows.

For a single row dict, `pd.DataFrame([row])` wraps it in a list to express one observation. DataFrame(row) with all scalar values does not supply that same row structure. Append(row) adds one dictionary; extend(list_of_rows) adds each dictionary from a returned list; append(list_of_rows) adds a whole list as one nested element.

### How the course uses these building blocks

Stats_to_rows chooses one row per player PER time control, not one per player. Game_to_row chooses one per game. Assignment 9's pokemon_to_row chooses one per Pokémon, with None in absent/hidden ability slots. These are different deliberate schemas, meaning choices of columns and what each row represents.

`pd.to_datetime(end_time,unit="s")` interprets recorded numbers as seconds since the Unix origin. The unit is important; a bare number does not tell the date converter its intended time scale. F1 numeric strings need parsing before arithmetic. Its driver reference can then be merged with a CSV to attach names, with unmatched newer records left visibly missing.

Quiz 5's residents and films are lists of URL STRINGS. Those strings are addresses of other records, not embedded person or film dictionaries. Lecture 21 explains how to fetch them separately. Decoding JSON does not automatically follow every link.

---

<a id="beginner-21"></a>

## 6. Lecture 21: what APIs, clients, and caching mean

Source: [Lecture21_APIs.ipynb](Lecture_21_APIs/Lecture21_APIs.ipynb)


### Client, server, API, and URL

A **client** is the program making a request. A **server** is the program receiving it and sending a response. An **API** is an agreed way for programs to interact. In this lecture, a web API lets our Python program request data at a URL and receive structured data, usually JSON.

A **URL** is an address. `https://api.chess.com/pub/player/hikaru/stats` has a shared base `https://api.chess.com/pub` and a path `/player/hikaru/stats` identifying the requested resource. Think of the base as which service to ask and the path as which information to ask for. A query string after ? can add options such as limit=100&offset=0.

### Sending the request

```python
import requests

HEADERS = {"User-Agent": "DATASCI185 learning example"}
url = "https://api.chess.com/pub/player/hikaru/stats"
response = requests.get(url, headers=HEADERS)
```

Import requests makes the HTTP library available. Get is the operation used to retrieve information. Its first argument is the full URL. Headers is a dictionary of extra request information. Here User-Agent identifies the program; it is not a player's name or an API password. The variable response stores what came back, not yet a decoded stats dictionary.

In the practice quiz, setup replaces requests.get with a saved-response implementation. You still call it in the same shape, but it reads local JSON instead of contacting the service. Do not assume a fictional quiz URL exists on the real internet.

### Did the request work? What was returned?

```python
if response.status_code == 200:
    stats = response.json()
else:
    print("Request failed:", response.status_code)
```

Status_code is an attribute containing the response status. In this lecture's expected requests, 200 indicates success; 404 means the requested resource was not found; 429 means too many requests; 5xx indicates a server-side problem. A response might still be JSON when unsuccessful, but it may contain an error message rather than the expected player fields.

Json() is a METHOD that decodes the response body. With parentheses, you get Python data. Without them, response.json is just a method object. This is the same function-versus-result distinction that caused your Quiz 4 getter mistake.

A failed network connection can raise an exception before a response exists; that differs from receiving status 404. A 200 body can also fail JSON decoding. The simple course examples handle selected failure modes, not every situation in a production application. Their saved-response checks do not prove live service availability.

### Following a URL stored inside the data

Suppose a planet dictionary contains residents=[url1,url2]. Each entry is text giving an address. It is not yet a resident dictionary. Quiz 5 A therefore requires: request the planet, decode it, loop through its resident URLs, request each one, decode the person, and append the person's name.

Put the final return AFTER the loop so every resident is processed. Returning inside the loop would stop after the first person. An empty residents list should produce an empty names list. A successful empty list is not the same as failing to fetch the planet.

### What is a cache?

A **cache** stores an answer so the program can reuse it. In this course it is a dictionary: keys are full URLs and values are decoded answers. Before requesting a URL, check whether its answer is already present.

For a familiar analogy: instead of asking the same person the same question twice, first look at the answer you wrote down. The downside is that the written answer can become outdated.

```python
cache = {}
num_requests = 0

def get_cached_json(url, use_cache=True):
    global num_requests
    if use_cache and url in cache:
        return cache[url]
    response = requests.get(url, headers=HEADERS)
    num_requests += 1
    if response.status_code != 200:
        return None
    data = response.json()
    cache[url] = data
    return data
```

This small teaching function keeps cache and the counter outside the function; the lecture improves organization by storing them on each client object. Global allows the function to reassign the outside integer counter; it is shown here to make the small example runnable, not as a requirement for the later class.

Use_cache is a parameter with default True. Omitting it permits reuse. Passing use_cache=False forces a request even when a stored answer exists. `url in cache` checks dictionary KEYS. The and requires both permission and an existing key before returning early.

Actual requests increase num_requests, including unsuccessful HTTP responses. A cache hit returns before the call and counter increment. A fresh answer for the same URL replaces the old value without increasing the number of keys. Returning None on failure gives the caller a signal it must check before indexing expected fields.

### Why put this in a class?

A class describes objects with their own stored information and methods. A client object can keep its headers, cache, request count, and pause setting together instead of relying on separate globals. Self means the particular object receiving a method call.

`client.get_stats("Hikaru")` uses that client object's settings and cached answers. In the lecture, get_stats builds a lowercase stats path and calls self.get_json. The class-level BASE_URL is shared service information; self.cache is each instance's separate dictionary. One client's request counter does not automatically belong to another client.

Get_profile and get_stats are convenience methods: you give a username instead of remembering the complete path. They RETURN get_json's answer. Omitting return would discard it. Save_cache writes the answer dictionary to a JSON file; load_cache restores saved answers, not proof that this instance made those requests.

Time.sleep(seconds) pauses the program. Time.time() gives a time reading so subtracting before/after readings measures elapsed seconds. The lecture pauses between actual requests to avoid rapid repeated traffic. A particular pause is a teaching setting, not a guaranteed match for every service's current limits.

### Adding a method through inheritance

MyChessComClient inherits ChessComClient: it can use its existing headers/cache/request methods and add get_games. The archive path uses `f"/player/{username.lower()}/games/{year}/{month:02d}"`.

An f-string inserts expressions inside braces. Lower() standardizes the username. The format :02d says format an integer with at least two digits, padding with zero: 3 becomes 03. Year and month identify which archive to request. Get_games forwards use_cache to the parent fetching method so the caller's freshness choice is respected.

### Turning fresh records into a larger table

Pd.concat STACKS tables. It does not match people by ID like merge.

```python
import pandas as pd

old = pd.DataFrame({"name": ["Ana"], "rating": [1500]})
new = pd.DataFrame({"name": ["Ben"], "rating": [1600]})
combined = pd.concat([old, new], ignore_index=True)
```

The first argument is a LIST of tables. The default axis=0 adds rows vertically. Ignore_index=True gives new row labels 0,1 instead of retaining repeated label zero from both inputs. The result has Ana and Ben; it does not replace Ana's rating with Ben's rating. Concat returns a new table, so keep the return.

If old/new contain the same game, concat alone includes it twice. Drop_duplicates(subset="url") defines duplicate identity by URL and keeps one row, first by default. Old-before-new with keep=first keeps the old version when a repeated game changes. A different update goal may require keep=last. Reset_index(drop=True) renumbers surviving rows without putting old index labels into another column.

### How RatingsTracker combines the earlier lectures

The tracker holds a client and a ratings table. The client obtains data; stats_to_rows turns nested JSON into rows; the tracker stores/updates those rows. This arrangement is called composition: one object contains/uses another.

Add_player changes the tracker's stored table and returns None. Refresh requests fresh stats, merges old/new ratings on username AND time_class, creates rating_before/rating_after with suffixes, and returns their difference in a comparison table. One player can have multiple time classes, so username alone is not enough to match records.

The original refresh replaces stored data with successful fresh rows. If some requests fail, that can omit their old rows from the stored replacement; the comparison table and storage update have different retention behavior. Decide an explicit last-known-data policy if extending the program.

### What is pagination?

A large result can be delivered in pieces called pages. In the F1 exercise, limit=100 asks for a page of up to 100 results and offset=100 skips the first 100. To get the complete dataset, start at offset zero and repeatedly advance until the offset reaches the reported total.

The response reports total as text, so int(total) makes it comparable to a numeric offset. A while loop repeats while offset<total. Append each page, update the offset, and eventually return the whole page list. Then loop through page→race→result because one race's results can be split across pages. Convert numeric strings before summing points by constructor.

### Related exercises, explained by the same ideas

- Lecture 21's game update converts old/new Unix-second timestamps with unit=s, obtains the most recent with max(), requests relevant months, stacks tables, and removes repeated URLs. A complete long-gap update must include intermediate months too.
- Result recoding checks whether your player is white or black before choosing the relevant outcome column. A list of specified draw codes is grouped into draw; value_counts(normalize=True)*100 yields category percentages.
- GM sampling uses random.sample(population,k) without replacement. Missing fetches and incomplete nested dictionaries need separate handling before rows are added. Grouping then produces mean ratings per time class.
- StreamingClient extracts a list of platform types from profiles. A missing optional platform key can fall back to [], while a failed profile fetch returns None. Flatten lists before counting platform occurrences.
- Quiz 5 B has NO cache. Each add_person requests a person AND their first film: two people therefore require four counted calls. Return the concatenated table and assign it in the caller.
- Assignment 9(a–c) follows ability links, flattens Pokémon dictionaries into consistent row columns, and uses a cached PokeClient to add row dictionaries to a table.

**Check yourself:** what does response.json refer to without parentheses? A method, not its returned data. Why count a 404? A real request occurred. Why not assume concat updates its input? It returns the combined table. Why not reuse a cache when fresh values are essential? A saved answer may be outdated.

## Related material and what to read next

- [Complete guide](STUDY_GUIDE_LECTURES_18_TO_21.md): worked Practice Quiz 5 A–G, Assignment 8, Assignment 9(a–c), Labs 8–9, and every lecture's existing summary.
- [Detailed reference](DETAILED_LECTURES_18_TO_21.md): additional argument forms, line-by-line client traces, intermediate results, and Lab 9 probability derivation.

This is a teaching guide rather than a claim about actual exam questions. Toy examples are designed to make individual meanings visible; larger data can introduce additional missing, repeated-key, schema, and network cases discussed in the detailed reference.
