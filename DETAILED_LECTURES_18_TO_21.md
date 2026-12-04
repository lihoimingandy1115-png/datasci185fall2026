# Detailed tutorial: Lectures 18–21 and Lab 9

**For every function’s purpose, input arguments, return/effects, small example, and course application, use the [function-by-function reference](FUNCTIONS_LECTURES_18_TO_21.md).**

**New to these concepts? Start with the [beginner walkthrough](BEGINNER_LECTURES_18_TO_21.md): terms introduced first, tiny examples, argument explanations, and results.**

This is the argument-by-argument and line-by-line companion to [the complete study guide](STUDY_GUIDE_LECTURES_18_TO_21.md). It explains the original lecture code, not only quiz answers: the types at each step, what parameters control, what is returned or changed, intermediate tables, boundary cases, and the assignment/quiz interpretations. Matching chapters are also appended to their notebooks under **In-depth walkthrough**.

The companion guide retains full Assignment 8, Assignment 9(a–c), Lab 8, Lab 9, and Practice Quiz 5 A–G walkthroughs. Together they cover the requested material; Assignment 9(d–f), Lecture 22, and Assignment 10 are later vectorization topics and are outside the 18–21 scope.

Code blocks are independent teaching examples. Import pandas as pd and numpy as np for tabular examples; use the corresponding notebook's setup for domain variables. Paths are relative to each source notebook's working folder. API examples explain the supplied implementations rather than promising current live service availability.

## Contents

1. [Merging: keys, row matching, arguments, and join sizes](#chapter-18a)
2. [Cleaning: string checks, mappings, parsing, and missing values](#chapter-18b)
3. [Recoding: apply, cut, endpoints, and fallback policies](#chapter-18c)
4. [Aggregation: grouping units, argument forms, and interpretation](#chapter-19)
5. [JSON: file functions, nested types, optional fields, and row schemas](#chapter-20)
6. [APIs: request flow, client state, caching, updates, and pagination](#chapter-21)
7. [Lab 9: text transforms and conditional probability denominators](#chapter-lab9)

<a id="chapter-18a"></a>

## 1. Merging: keys, row matching, arguments, and join sizes

Source: [lecture_18a_merging.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18a_merging.ipynb)


### First decide what one row means

The F1 results table has a row for a driver's result in a race. The races table describes races. The circuits table describes tracks. They are related tables at different levels of detail. A result's raceId tells you which race it belongs to; that race's circuitId tells you where it happened. An index such as 0,1,2 is just the current row label and is not automatically a real-world identifier.

When following the lecture's manual lookups, `df_results.iloc[result_row, :]` returns one result as a Series. `result_row` is an integer position, while `:` means every column. Reading `race_result["raceId"]` produces the key value. `df_races.query("raceId == @race_id")` returns a DataFrame of matching race rows. The @ says race_id is a Python variable; raceId is a table column.

`race_info["year"].item()` then extracts the single element from a one-element Series. Item is not “give me the first result no matter what”: it requires exactly one element. Zero matches and multiple matches should prompt an investigation of the lookup/key rather than blindly taking a row.

### The merge signature and what each argument controls

```python
joined = pd.merge(
    left=results,
    right=races,
    how="left",
    on="raceId",
    suffixes=("_result", "_race")
)
```

| Argument | Value here | Question it answers |
|---|---|---|
| left | results DataFrame | Which is the first input table? |
| right | races DataFrame | Which other table contains related information? |
| on | "raceId" | Which shared column's VALUES must match? |
| how | "left" | What happens to unmatched records? |
| suffixes | pair of strings | How should overlapping non-key column names be distinguished? |

`on` chooses the matching rule. `how` chooses which matches/unmatched observations survive. They solve different problems. A left merge does not mean “match by the left table's row number.”

The default how is inner, not left, so specify left when keeping every primary observation is part of the task. Inner keeps only matches; right preserves the right table's observations; outer includes unmatched observations from either table. When a key has several matches, a merge represents those combinations—it does not guess which one you meant.

If key labels differ, use `left_on="driverId", right_on="driverRef"` instead of on. If using named index levels, Pandas can sometimes match them by name; `.reset_index()` first can make that relationship easier to inspect. Do not mix up the key's name and its data values.

### Work a tiny example by hand

```python
results = pd.DataFrame({"raceId":[18,18,99], "points":[10,8,2]})
races = pd.DataFrame({"raceId":[18,19], "year":[2008,2009]})
joined = pd.merge(results, races, on="raceId", how="left")
```

For each result row, look for that raceId in races. Both raceId 18 rows get year 2008. RaceId 99 has no match and gets a missing year. RaceId 19 does not create an output row because there was no corresponding left-side result.

| raceId | points | year |
|---|---|---|
| 18 | 10 | 2008 |
| 18 | 8 | 2008 |
| 99 | 2 | missing |

This is many-to-one: many results can match one race description. The description is repeated as needed; the observations are not averaged together.

### Why row counts can grow

Suppose the right table has two descriptions for raceId 18. Each of the two left rows then has two matches: that key produces 2×2=4 rows. This is why the statement “a left merge keeps exactly the same number of rows” is incorrect. It preserves each left observation's participation, potentially repeatedly.

Useful optional arguments are `validate="many_to_one"`, which checks that right keys are unique, and `indicator=True`, which adds a source-match column useful for investigating unmatched records. These are extensions for checking your reasoning, not required decorations on every class exercise.

### Columns, suffixes, and two successive joins

`df_scores[["title","imdb_score"]]` uses an inner list of column labels and an outer DataFrame selection. Keep the key plus the information requested; leaving out title would make the intended match impossible. Selecting a column alone with one string returns a Series rather than the desired two-column table.

When a race and a circuit both have name columns, suffixes distinguish those meanings. The pair's first suffix is for a left-side overlap and second for a right-side overlap. The shared on key is not duplicated just because it appears in both inputs.

The F1 workflow first merges results with races on raceId; then the returned table contains circuitId, enabling a second merge with circuits on circuitId. Preserve the result of each call, because merge returns a DataFrame rather than modifying its input tables.

### Assignment and quiz applications

- **Assignment 8(c):** movies is primary; select title and imdb_score from the secondary table; left-merge on title. Director is intentionally excluded. A title is sufficient for this supplied exercise, but a larger movie database with remakes would need a stronger identifier.
- **Quiz 5(E):** county-candidate votes are the primary observations, and the region lookup has one row per state. Merge on state, then explicitly select region,state,county,candidate,total_votes in the requested order.
- **Lecture county challenge:** county names repeat across states, so match on `["state","county"]`. A county-only match produces cross-state combinations.
- **Lecture 19 merge-back:** driver summaries attach to results by driverId. Team-race summaries need both raceId and constructorId.
- **Lecture 21 before/after comparison:** player ratings need username AND time_class, because a player has several rating categories.

Before trusting a join, check the unit of a row, key uniqueness on the lookup side, output length, and missing attached values. A successful function call does not establish a correct relationship.

---

<a id="chapter-18b"></a>

## 2. Cleaning: string checks, mappings, parsing, and missing values

Source: [lecture_18b_cleaning.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18b_cleaning.ipynb)


### Three different questions that look similar

1. **What does it mean?** A string such as "eighteen" represents a known quantity if that is the intended data convention.
2. **How is it stored?** `"18"` is text; `18` is numeric. Visually similar output does not make their types identical.
3. **What can an operation parse?** A conversion may accept "-7" even though a string-character check says it is not numeric.

Check `type(df)` for the container, `df.dtypes` for column storage types, and selected individual values when diagnosing mixed contents. Object dtype alone does not identify every cell's exact type. String storage can also use a dedicated string dtype; do not memorize “strings are always object.”

### String operations: the accessor and the method

```python
mask = circuits["alt"].str.isnumeric()
bad_rows = circuits.query("alt.str.isnumeric() == False")
bad_values = pd.unique(bad_rows["alt"])
```

Read the first expression left to right. circuits["alt"] selects a Series. `.str` supplies element-wise string operations. `.isnumeric()` invokes one operation and returns a Boolean-like Series corresponding to the entries. `.str.isnumeric` without parentheses would retrieve the method, not the computed mask.

Isnumeric takes no threshold argument: it asks whether the string consists of numeric characters. For this course's ordinary examples, "25" passes but "-25", "25.5", "25 mg", and "1,000" fail. That is a character predicate, not a full parser for signed/decimal measurements. Empty strings fail; missing or mixed-type data require inspecting how the result represents missingness before building a mask.

`pd.unique(values)` returns distinct values in encounter order, not sorted values or frequency counts. `series.unique()` is the method form. `series.nunique()` returns the NUMBER of unique nonmissing values by default. For Quiz 5(C), first filter both rider_type=='casual' and duration.str.isnumeric()==False, then extract unique durations. Filtering only on corruption includes member-only entries and answers the wrong question.

### Replacement has a mapping, not a parsing algorithm

Two common forms are:

```python
clean = values.replace({"eighteen":18, "1,250":1250})
clean = values.replace(corrupted, replacements)
```

| Input | Meaning |
|---|---|
| Dictionary | Each key is a recorded value; its value is the chosen replacement |
| Two lists | corrupted[i] is replaced by replacements[i] |
| Receiving Series | Limits the operation to that selected column |
| Assignment back | Stores the returned corrected Series in the table |

The second form is Quiz 5(D)'s requested one-call replacement. The supplied lists change between runs, so hardcoded examples do not solve the randomized problem. Every matching occurrence is replaced, not just the first occurrence of each corrupted form.

Replacement of exact whole-cell values is different from changing characters within each string. `series.str.replace(",", "", regex=False)` removes commas inside strings; `series.replace({"1,250":1250})` targets that complete recorded value. Regex=False says to treat the pattern literally. Do not use character stripping to “recover” written-out numbers: removing letters from eighteen yields no numeric meaning.

### Parsing with to_numeric

```python
inventory["count"] = inventory["count"].replace(corrupted, replacements)
inventory["count"] = pd.to_numeric(inventory["count"], errors="raise")
total_count = inventory["count"].sum()
```

`arg` is the values to convert. `errors="raise"` is the default: unexpected unparseable data stop the calculation so you can inspect the cause. `errors="coerce"` instead turns unparseable entries into missing numeric values. Neither option learns that eighteen means 18; replacement supplies that interpretation.

The return is numeric data (a Series when given a Series), and you must assign it if you want to replace the original text column. Returning a cleaned temporary without saving it leaves subsequent calculations using the original data.

Sum after parsing. With strings, an operation may concatenate text rather than add quantities, or raise an error for mixed types. `len(inventory)` counts rows; `inventory["count"].count()` counts nonmissing entries; sum adds quantities. They are different even when all columns are named count.

### Missing information is not zero

A missing altitude does not establish sea level, and a missing vote count does not establish zero votes. Replacing missing values with zero changes the data's meaning. `.isna()` detects missing values; `.notna()` detects observed ones. Do not compare to np.nan with ==: NaN does not behave like an ordinary equal-to-itself value.

Numeric means normally skip missing values, so converting recoverable strings to missing changes the observations and denominator in the average. In the circuits example a known missing marker can reasonably become missing, but in the survey ages example written numbers can be corrected. Always inspect what coercion would discard.

### Renaming versus replacing, and saving versus mutating

```python
renamed = df.rename(columns={"votes":"total_votes"})
df["country"] = df["country"].replace({"USA":"United States"})
df.to_csv("clean_output.csv", index=False)
```

Rename's `columns` mapping changes labels. Replace changes data values. The key must match the old label exactly: Uniform_Resource_Locator and Uniform Resource Locator are different strings, as the lecture's inconsistent example shows. Inplace=True, when supported, changes the receiving object and normally returns None; do not assign that return back to df. It is not a guarantee of zero allocation.

To_csv's first argument is the output path. Index=False excludes the row labels from the CSV. The default index export can show up as an extra Unnamed column on re-reading. Save to a distinct output path to preserve the raw source. CSV does not carry a complete Python schema, so check shapes, labels, and dtypes after a round trip.

### How the assignment uses the whole process

Assignment 8(a) combines all four tasks: diagnose characters, find unique problematic forms, deliberately map them to intended quantities, then establish a numeric column and compute a mean. Its text uses `.str.is_numeric`, but the actual method is `.str.isnumeric()`.

Quiz 5(C) stops at diagnosis for casual bike riders; it does not ask you to delete or repair them. Quiz 5(D) gives the mapping and asks for a corrected numeric total. Assignment 8(b) standardizes country category labels rather than numeric data. The election exercises also remove an aggregate United States row before calculating statistics over states: even perfectly numeric records can belong to the wrong population for a question.

---

<a id="chapter-18c"></a>

## 3. Recoding: apply, cut, endpoints, and fallback policies

Source: [lecture_18c_recoding.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18c_recoding.ipynb)


### Recoding can change type and meaning

Replacing a misspelled country fixes a representation. Recoding age into child/adult creates a new derived category. Latitude to hemisphere, wages to wage groups, and detailed outcomes to win/draw/loss are transformations that intentionally discard some detail for a useful analysis.

Prefer a new column when you need to keep the original measurement. Once a wage is replaced by "High", you cannot recover its exact amount from that label alone.

### Series.apply: what is passed to your function?

```python
def mileage_group(mpg):
    if pd.isna(mpg):
        return None
    if mpg <= 20:
        return "Low mileage"
    if mpg <= 34:
        return "Medium mileage"
    return "High mileage"

cars["mileage_apply"] = cars["mpg"].apply(mileage_group)
```

In this scalar-function use, apply calls mileage_group on each mpg entry and collects the returns in a Series retaining the original index. The argument is a number, not the entire DataFrame or a row Series. The function must return a label; printing the label produces None returns instead.

Passing mileage_group means “let apply call this function for each value.” Passing mileage_group() means “call it now with no argument, then pass its result,” which is not what you need. Extra parameters can be supplied explicitly: if f(value,threshold) is defined, `series.apply(f, args=(20,))` supplies threshold 20 to each call. The comma makes a one-element tuple. This is an optional extension; a global threshold is not the only way to parameterize a rule.

The second <=34 branch only runs after the <=20 branch returned, so its effective interval is 20<mpg<=34. The final return handles >34. The missing guard matters because missing floats do not satisfy the comparisons and would otherwise be mislabeled High.

### pd.cut: argument-by-argument

```python
cars["mileage_cut"] = pd.cut(
    x=cars["mpg"],
    bins=[-np.inf,20,34,np.inf],
    right=True,
    labels=["Low mileage","Medium mileage","High mileage"]
)
```

| Argument | Meaning |
|---|---|
| x | The one-dimensional numeric measurements to classify |
| bins | Ordered interval EDGES, not category centers |
| right=True | Include each right endpoint, forming (a,b] intervals |
| labels | Category name for each interval, in the same order |
| include_lowest=True | Optional: include the first finite left endpoint too |

Four edges define three intervals and require three labels. With right=True, these are (-infinity,20], (20,34], (34,infinity]. Twenty belongs to Low and 34 to Medium. Right=False would instead produce [a,b) intervals, moving boundary values to the following group.

Infinite outer edges cover every finite measurement without guessing extrema. They do not validate whether a negative wage or impossible latitude is meaningful; validate those values separately. With finite bins=[0,20,34,100], default right-closed bins exclude zero and values above 100. Uncovered values and missing inputs get missing categories. Include_lowest solves the first-endpoint inclusion problem, not missing values or data beyond the final edge.

Cut returns a categorical Series for a Series input. Labels are category values; you do not get the original numerical measurements back. Ordered categories can retain a meaningful Low→Medium→High ordering distinct from alphabetical order. Apply may produce ordinary string/object labels instead; identical values need not imply identical dtypes.

### Dictionary recoding and fallback behavior

`series.replace(mapping)` changes known keys and leaves unknown values unchanged. `series.map(mapping)` instead makes unmapped values missing. A custom function using `mapping.get(value,"Other")` gives a third explicit fallback. Pick the policy rather than assuming all three are equivalent.

This matters for the United States aggregate row in the state/region exercise. A dictionary of state names does not define its region. A “Not a state” label, unchanged United States string, and missing result tell different stories.

### Trace a wage category through Assignment 8

Edges [-infinity,50000,100000,200000,infinity] label Low,Medium,High,Elite. A wage of 100000 is Medium, because it is the right endpoint of the second interval. A wage of 100000.01 is High. This recoding then becomes the grouping variable for cost_per_rating.

Each player's ratio is wage_eur/overall. Grouping those ratios and taking mean answers average individual ratio. It is NOT generally sum(wages)/sum(ratings): the latter weights ratios differently. For wages [100,100] and ratings [10,100], mean ratios=(10+1)/2=5.5, whereas total wage/total rating=200/110≈1.818.

### More applications

- **Quiz 5(G):** implement both apply and cut with the exact mpg boundaries above. One correct method does not satisfy a request for two methods.
- **Lecture altitude exercise:** use edges [-infinity,45,145,infinity]; exactly 145 is Medium. Do not store altitude labels in a column called hemisphere and overwrite geographic meaning.
- **Lecture 21 results:** a scalar function maps win to win, a specified list of draw codes to draw, and other codes to loss; use the player's white or black result column according to their side.
- **Lab 9 normalization:** lowercase text before counting so Room/room become the same category; the representation rule changes the observed distribution.

Check boundary values, missing inputs, and uncovered intervals. Compare two implementations on observed measurements with `(a == b).all()`; a Boolean Series is not a single condition for a plain if statement.

---

<a id="chapter-19"></a>

## 4. Aggregation: grouping units, argument forms, and interpretation

Source: [Lecture19.ipynb](Lecture_19_grouping_aggregating/Lecture19.ipynb)


### A GroupBy object is a plan, not the final statistics

`groups = df.groupby("driverId")` associates each driver ID with its result rows. It returns a DataFrameGroupBy object. `groups["points"]` selects the measurements within those groups and returns a SeriesGroupBy. Only `.mean()` requests the per-driver means and returns a Series indexed by driver ID.

Select several columns with `groups[["points","laps"]]` and mean yields a DataFrame with both group summaries. A one-column Series and a one-column DataFrame support some different arguments, so keep checking the type through a chain.

### groupby arguments and their consequences

| Argument | Example | Meaning |
|---|---|---|
| by | "region" or ["raceId","constructorId"] | Column(s) defining a group's identity |
| as_index | False | Put group keys in ordinary output columns instead of the usual grouped index |
| sort | False | Do not sort group keys as part of grouping; this does not rank by the statistic |
| dropna | False | Include missing grouping keys rather than silently excluding them |
| observed | True | For categorical keys, show observed groups rather than all unused category combinations |

Set a relevant option explicitly if the distinction affects your answer; defaults can depend on installed Pandas versions, especially for categorical behavior. Sorting group KEYS is not the same as sorting output VALUES with sort_values.

For two keys, a group is one unique pair, not either key independently. Driver1 in race18 and driver1 in race19 can have different group identities when both keys define the group.

### Count, total, distinct count, and average on a worked example

```python
example = pd.DataFrame({"team":["A","A","A","B"],
                        "score":[10,20,np.nan,90],
                        "person":["Ana","Ana","Ben","Cy"]})
summary = example.groupby("team").agg(
    rows=("score","size"), recorded=("score","count"),
    total=("score","sum"), mean_score=("score","mean"),
    people=("person","nunique")
)
```

For A: rows=3, recorded=2, total=30, mean_score=15, people=2. The missing score contributes a row but no numeric measurement. Ana appearing twice contributes two observations but one distinct person. For B all counts are one, total and mean both equal 90. That numerical coincidence does not make total and mean interchangeable.

Standard deviation describes spread within a group. Pandas std uses a sample denominator by default (ddof=1), so one observed value does not have a defined sample standard deviation. NumPy std in an earlier lab has a different default; a different result need not mean one computation is broken.

### agg has several input forms

1. `series.agg(["mean","std","min","max"])`: apply several summaries to the same Series and return a Series indexed by statistic name.
2. `df.agg({"A":["sum","min"], "B":["max"]})`: choose operations per input column; the output can contain missing cells where an operation was not requested for a particular column.
3. `groups.agg(mean_points=("points","mean"), appearances=("points","size"))`: named GROUPED aggregation makes output columns with those names, one output row per group.
4. `df.agg("mean", axis="columns")`: average across selected numeric columns separately for each input row; return a Series retaining the row index.

The ungrouped named-aggregation example in the lecture has another layout: output names label rows and source variables remain columns. Do not transfer the grouped layout assumption to every use of agg. Inspect `.index`, `.columns`, and type.

For a two-dimensional table, axis=0 (or index) aggregates down the rows separately per column; axis=1 (or columns) aggregates across columns separately per row. Say which dimension disappears instead of memorizing “axis zero means rows” without an operation in mind. Only average columns whose quantities can meaningfully be combined.

### Functions as arguments in custom aggregation

```python
def count_high_ratings(ratings):
    return (ratings >= 4.5).sum()

branch_summary = sales.groupby("Branch").agg(
    branch_revenue=("Revenue ($)","sum"),
    mean_rating=("Customer Feedback (1-5)","mean"),
    num_hi_ratings=("Customer Feedback (1-5)",count_high_ratings)
)
```

The custom function receives ONE group's Series and returns ONE value. The threshold comparison makes a Boolean Series; sum counts true cases. Pass the callable, not a call with no argument. Built-in recognized operation strings such as "mean" are different from arbitrary invented strings such as "count_high_ratings", which Pandas does not resolve to your local function automatically.

### Read the full ranking chain

```python
top5 = (df_results.query("raceId >= 500")
        .groupby("constructorId")["points"]
        .mean()
        .sort_values(ascending=False)
        .iloc[:5])
```

Query returns a filtered DataFrame. Groupby constructs groups using only those retained observations. Selecting points yields grouped Series data. Mean makes a Series of summaries. Sort_values orders its values highest first. Iloc[:5] takes its first five positions. The Series index still holds constructor IDs, not ranks 0–4.

Putting the race filter after aggregation is not equivalent: raceId might no longer exist, and the aggregation would already have included earlier races. A condition on a summary (mean_points>5) belongs after that summary exists.

### Attaching group summaries back to observations

Merge drivers_agg onto df_results by driverId. Now every result can be compared with that driver's overall average: points-mean_points. Grouping reduced the table to one row per driver; merge-back restores detail while attaching that driver-level context. A scatter plot with mean_points on x and individual points on y shows result-level variation around typical performance.

For team-race statistics merge by both raceId and constructorId. A constructor-only merge repeats each result for its summaries from other races. Aggregation keys become the merge keys because they define exactly what each summary describes.

### Assignment and quiz interpretations

- **Assignment 8(f):** sum Units Sold and mean Revenue ($) by Category. One is a total quantity, the other an average sale-record amount; naming both total would be misleading.
- **Assignment 8(g):** totals, means, and a custom count coexist because agg lets you choose a different operation per output.
- **Quiz 5(F):** filter Howie Hawkins then average county-candidate vote rows by region. It is not an average over state totals. The intended input is the merge from E, despite the question's C typo.
- **Lecture 20:** average player win percentages weights players equally; combining all wins/all games weights players by games played. A player at 1 win/1 game and another at 0/99 games have mean percentages 50%, but pooled percentage 1%.
- **Lab 9:** value_counts is an aggregation over token/trigram categories. After counting, categories become index labels and numeric counts become values.

---

<a id="chapter-20"></a>

## 5. JSON: file functions, nested types, optional fields, and row schemas

Source: [Lecture20_JSON.ipynb](Lecture_20_JSON/Lecture20_JSON.ipynb)


### Text containing braces is not automatically a dictionary

`'{"name":"Ana"}'` is a Python string containing JSON text. Calling json.loads parses that text. Its result can be a dictionary, list, or scalar depending on the JSON—not every JSON document has an object at its root.

| JSON notation | Resulting Python form |
|---|---|
| {"x":1} | dictionary |
| [1,2] | list |
| "hello" | string |
| true / false | True / False |
| null | None |

JSON uses double-quoted strings, lowercase Boolean/null literals, and string object keys. A Python dictionary's repr containing single quotes is not automatically valid JSON. Invalid text raises JSONDecodeError when parsed.

### The four json functions and open arguments

| Call | Input | Output / effect |
|---|---|---|
| json.loads(text) | JSON string | Parsed Python object |
| json.dumps(data, indent=4) | JSON-compatible Python data | JSON string with readable indentation |
| json.load(file) | Open readable file object | Parsed Python object |
| json.dump(data,file,indent=4) | Python data and writable file | Writes JSON; does not return the text |

The s means string. Loads does not open a file path. Load does not accept a dictionary that has already been decoded. Dump writes to a file object; dumps returns a string that can then be printed or stored.

```python
with open("chess_raw_data/stats_hikaru.json", "r", encoding="utf-8") as file:
    stats = json.load(file)
```

Open's first argument is a file path. Mode r reads, while w writes and replaces existing contents. Encoding identifies how bytes and text are translated. The with block closes the file even if something fails inside it. It does not erase the loaded dictionary afterward. File.read() is a different operation that gives raw text; json.load combines reading and parsing.

Indent=4 controls visual whitespace, not data meaning. A JSON round trip does not preserve every Python type: integer dictionary keys return as strings and tuples return as lists. Pandas timestamps are not automatically ordinary JSON scalars; choose a serialization representation rather than assuming every Python object is supported.

### Trace every indexing step and its type

```python
username = archive["games"][0]["white"]["username"]
```

| Expression | Expected type in this dataset | Reason |
|---|---|---|
| archive | dict | One archive response |
| archive["games"] | list | A sequence of games |
| archive["games"][0] | dict | First game record |
| ...["white"] | dict | White player's record |
| ...["username"] | str | One recorded username |

Square brackets select a key from a dict or a position from a list. A wrong key gives KeyError; a nonexistent list position gives IndexError; calling a method on None can give AttributeError. These errors tell you which expected level of structure was absent. Start with type and keys at the current level, rather than guessing a long chain.

Len(stats) counts top-level keys, not all nested games. Len(archive["games"]) counts games. Keys() lists available keys at the current dictionary level and takes no depth argument.

### Missing key, empty list, null, and failed fetch

`d.get(key, default)` returns the recorded value if the key exists and default only if it does not. Default is None when omitted. It does not treat an existing None as an absent key.

```python
accuracies = game.get("accuracies", {})
white_accuracy = accuracies.get("white")
```

This handles a missing accuracies key by substituting an empty dictionary, then supplies None for an absent white accuracy. It assumes any existing accuracies value is a dictionary. If a source can explicitly use null there, handle that case too. Do not add fallback zeros unless zero is the intended recorded measurement.

In Lecture 21, None can also be a client-defined failure signal. An empty platform list means a successful profile with no platforms; None means no usable profile was obtained. Those states should not be silently counted as identical outcomes.

### Why list-of-dictionaries is a useful table format

```python
rows = []
for game in archive["games"]:
    rows.append({"url":game["url"],
                 "white_name":game["white"]["username"],
                 "white_rating":game["white"]["rating"]})
df_games = pd.DataFrame(rows)
```

Each appended dictionary expresses the same column schema for one observation. Dictionary keys become column labels and each dictionary becomes one row. A scalar-only dictionary passed directly to DataFrame does not say how many rows to construct; `[row]` does. A raw nested dictionary can instead produce dict-valued cells or unintended rows from its list entries.

Choosing one row per GAME differs from one row per PLAYER PER TIME CONTROL in stats_to_rows. The latter loops through selected time controls, looks up last/best/record subdictionaries, and emits one row for each available control. Username is repeated intentionally because the row unit includes time_class.

`rows.append(row)` adds one row dictionary. `all_rows.extend(player_rows)` adds the contents of a returned list of rows. `all_rows.append(player_rows)` would add the entire list as one element, introducing an unwanted extra nesting level. Both append and extend mutate a list and return None.

### Dates, numeric strings, and the later merge

`pd.to_datetime(series, unit="s")` interprets numeric values as seconds since the Unix origin. The unit argument is essential for the timestamps supplied here. The result is datetime-like data, enabling max, year/month extraction, and time comparisons. Timestamp conversion alone does not state a user's timezone; if timezone-aware analysis is needed, make that choice explicitly.

The F1 JSON exercise stores grid/position/points as strings. `.astype(int)` and `.astype(float)` request explicit conversions when values are valid. They are not recovery strategies for malformed strings; clean or inspect failures first. Then rename driverId to driverRef or use differing-key merge arguments to connect API identifiers to the CSV names. Some newer drivers have no record in the older CSV, so a missing name after a valid left merge can be a real coverage gap.

### Assignment and quiz applications

- **Assignment 9(a):** abilities is a list; its first entry's ability value is a dictionary containing a name and a URL. Fetch the URL separately to obtain the ability record.
- **Assignment 9(b):** initialize optional type/ability fields to None. Hidden abilities remain None in the original requested slot; do not compact later abilities into earlier positions. Stats use their recorded names, with hyphens replaced by underscores for the requested columns.
- **Quiz 5(A):** residents are URLs. Fetch each one, decode its dictionary, and append name in original order. Decoding the planet does not automatically follow links.
- **Quiz 5(B):** films[0] is the URL of the first listed film. Fetch it, then read title. First listed is not an instruction to independently sort by release date.

The key habit is to name the current TYPE and row UNIT before moving to the next step. Most nested-data errors are a skipped level, a missing call, or the wrong assumption about what a list element contains.

---

<a id="chapter-21"></a>

## 6. APIs: request flow, client state, caching, updates, and pagination

Source: [Lecture21_APIs.ipynb](Lecture_21_APIs/Lecture21_APIs.ipynb)


### requests.get arguments, and the response contract

```python
response = requests.get(url, headers=HEADERS)
```

URL is the full resource address. Headers is a dictionary of request metadata; the User-Agent value identifies the program. The response object is not the JSON dictionary. `.status_code` reads a numeric attribute and `.json()` calls the decoder method. In this lecture, the expected success status is 200; non-200 responses are printed and handled as unusable data.

An optional general-purpose form is `requests.get(url, params={"limit":100,"offset":0}, headers=HEADERS, timeout=10)`. Params encodes query parameters into the URL. Headers does not select a DataFrame column or set cache contents. Timeout prevents an unbounded wait under the library's timeout semantics; it is not a guaranteed total wall-clock deadline. The lecture's offline stand-in accepts requests-like arguments but simulates only a limited response contract, so test live-network exception handling separately if building a real application.

A 404 is a received unsuccessful response. A connection failure can instead raise an exception before any response object exists. A 200 body can still fail JSON decoding. The course's simple status branch addresses one of these layers, not every possible failure. The recorded API limits and historical account statuses in the notes are context, not a verified statement about today's services.

### Trace ChessComClient.get_json line by line

The constructor stores headers, sleep_seconds, an empty cache, and num_requests=0 on EACH instance. BASE_URL is a class-level constant. The method receives self, a path such as /player/hikaru/stats, and use_cache=True by default.

1. Build url by concatenating the base URL and path. A full URL passed as path would duplicate the base.
2. Evaluate `use_cache and url in self.cache`. If use_cache is false, do not use the stored answer. If true and present, return the cached object immediately.
3. Otherwise call requests.get with the instance headers.
4. Increment num_requests: a real call occurred even if its status is 404.
5. Pause with `time.sleep(self.sleep_seconds)`. This call blocks execution; it does not fetch or decode anything.
6. If status is not 200, print status and URL and return None.
7. Decode successful JSON, assign it under the URL key, and return it.

| Call sequence for one valid URL | num_requests afterward | cache keys afterward |
|---|---|---|
| First normal fetch | 1 | 1 |
| Second normal fetch, cached | 1 | 1 |
| Forced fetch with use_cache=False | 2 | 1 |
| Failed fetch for another URL | 3 | still 1 |

The counter measures actual requests in this implementation; dictionary length measures distinct successful URL keys. Replacing an existing cached answer does not add another key. A cache hit skips the pause too because it returns before the fetching section. Time.time() before/after calls can illustrate the difference, but elapsed timing includes more than network latency.

`get_stats(username,use_cache=True)` lowercases the name, builds the stats path, and returns `self.get_json(...)`. That return passes the decoded object back to its own caller. Omitting return would perform work but lose the result. The flag is forwarded so requesting fresh stats through the convenience method actually bypasses the underlying cache.

Save_cache writes the dictionary as JSON. Load_cache restores stored answers but does not retroactively increment the current client's request count. Cache objects are ordinary Python references: returning a cached dictionary does not make a protective copy, so mutating that dictionary can change the cached answer.

### Instance mutation versus returning a new table

RatingsTracker holds a client and a ratings DataFrame. This is composition, not inheritance: the tracker USES a client. Stats_to_rows stays a separate transformation because it works with either file-loaded or API-fetched dictionaries.

Add_player checks whether a username is already tracked, fetches stats, exits on None, converts them to row dictionaries, makes a new table, and reassigns self.ratings after concatenation. It changes the tracker and implicitly returns None.

By contrast, Quiz 5's add_person and Assignment 9's add_pokemon receive a table and RETURN the combined table. The caller must use `df = client.add_person(df,url)`. The similar names do not imply the same mutation/return contract.

### concat arguments and preservation of observations

```python
combined = pd.concat([df_old,df_new], axis=0, ignore_index=True)
```

The first argument is a collection of tables. Axis=0 stacks observations vertically. Axis=1 would align indexes and place columns side by side, which is a different operation. Ignore_index=True creates fresh row labels; it does not remove duplicate games. Columns align by labels, so an unexpected new column name can produce additional columns with missing cells. Check schemas when combining data from different sources.

`combined.drop_duplicates(subset="url", keep="first")` defines duplicate identity by the game URL. Keep=first preserves the old record if old was stacked before new. Keep=last favors the latest stacked version. Neither is universally correct: decide whether the goal is adding unseen games or replacing changed record details. Assign the returned table unless deliberately using an in-place operation.

Reset_index(drop=True) renumbers surviving rows without exporting old index labels as a data column. This changes labels, not real game identity.

### refresh arguments and two-key comparison

Refresh gets the unique tracked usernames and calls get_stats(...,use_cache=False) for each. It collects successful rows, makes df_new, and left-merges old/new selected rating columns using on=[username,time_class] and suffixes=(_before,_after). Then change=rating_after-rating_before.

The left merge preserves old comparison keys; missing after values can reveal unsuccessful/missing new data. However the lecture implementation THEN sets self.ratings=df_new, so partial request failure can drop a failed player from the stored snapshot. The comparison's retention is not a promise that the tracker retained last-known state. The all-failed case returns None before replacement. This difference matters when designing a reliable update policy.

### Archive exercise: timestamps, schema, and duplicate identity

Convert end_time in old and new data with unit=s; compare dates after conversion, not incompatible strings and numbers. The newest old date comes from `.max()`, and `.year`/`.month` supply archive path components. `{month:02d}` uses integer formatting with width two and leading zeroes. A March path has 03, not 3. The child get_games method inherits its parent's cache and request behavior.

Time_control can be inferred as numeric in CSV but arrive as text in JSON. Astype(str) makes the intended schema consistent before concatenation. It does not change the time-control meaning or recover malformed records automatically.

The exercise requests the newest stored month and possibly today's month. That is sufficient only under its limited intended history. Across a multi-month gap, a general updater must cover intermediate (year,month) pairs, including year boundaries. Comparing month numbers alone misses a January-to-next-January gap. The notebook's February 2023 example is explicitly an illustration, not a full implementation of that update exercise.

### Recoding and GM statistics

Group_result accepts one detailed outcome string. If win, return win; if a member of the specified draw-code list, return draw; otherwise return loss. Apply white_result when the chosen player is white and black_result when black. Value_counts(normalize=True) returns category proportions among the recorded values; multiplying by 100 expresses percentages. Round(1) controls numeric rounding, not necessarily a fixed textual format.

For a GM sample, random.seed fixes the Python random sequence for the same sampling calls; random.sample(population,k) selects k entries without replacement and needs a sufficiently large population. It is distinct from NumPy's random generators. Use a GM-specific loop variable so you do not overwrite the selected player's username.

Catch KeyError around stats_to_rows when nested data are incomplete. Convert one GM fully before extending all_rows so a conversion failure does not leave half that GM's rows already inserted. Count the failure once per skipped GM, not once per missing time control. An entirely empty collected table needs handling before grouping because it has no defined columns from its row dictionaries.

For streaming profiles, get(key,[]) supplies an empty list when no platform key exists. A successful empty list is different from a failed fetch's None. Extend the combined platform list with each person's list; appending the list creates a nested list. Value_counts then counts platform occurrences; someone streaming on two platforms contributes to both. Guard an empty ranking before selecting its first or last label.

### Pagination: loop termination is part of correctness

The F1 exercise requests limit=100 and advances offset by 100. Start offset=0,total=1 so the first request occurs. Each parsed response provides the total as text; convert it to int before comparison. Append each PAGE dictionary to pages, then update the offset and pause. Continue while offset<total. The sample cached season has offsets 0,100,200,300,400 and 479 total results; those numbers describe the supplied cache, not a hardcoded general season rule.

Then use three loops: each page, each race within that page, each result within that race. A race can be split across pages, so its reappearance does not mean the contained results are duplicated. Extract context such as round/raceName from the race, driver/constructor IDs from nested result dictionaries, and parse points as float before summing by constructor. A function that returns only the first page or a loop that counts races rather than results is incomplete even though it may display plausible rankings.

### Practice Quiz 5 A–B and Assignment 9(a–c)

A's get_resident_names receives a FULL URL, requests the planet, loops over resident URLs, requests each person, appends name, then returns AFTER the loop. Returning inside the loop stops at the first person. Preserve list order. An empty residents list returns an empty names list.

B's SwapiClient has headers and a counter but NO cache. Get_json must count each received request and return None for a bad status before trying to use success data. Add_person uses self.get_json for the person and first listed film, so both calls are counted. Two valid people require four calls. Calling requests.get directly inside add_person would fetch data while bypassing the instance's accounting. Adding a cache would change the expected count and is not part of that quiz's contract.

Assignment 9 separates pokemon_to_row from PokeClient.get_json in the same way that the lecture separates stats_to_rows from fetching. Its add_pokemon wraps the row in a list and returns concat's result. A failure guard returning the unchanged df preserves the caller's table instead of assigning None or appending an invalid row.

### What assertions can and cannot establish

Assertions can check expected types, unique URLs, preserved old games, valid group labels, and request counts for the exercise. Passing them does not prove live-network reliability or correctness for every untested schema. Understand the invariant each assertion checks: a length check alone does not establish correct matching, and a correct printed number alone does not establish that the specified setter/client method was used.

---

<a id="chapter-lab9"></a>

## 7. Lab 9: text transforms and conditional probability denominators

Source: [Lab_09.ipynb](Lab_09/Lab_09.ipynb)


### Token extraction arguments and output

`hotels["review"].str.findall("[A-Za-z']+")` applies the supplied regular-expression pattern to each review string and returns one list of matches per review. Square brackets in the pattern define allowed characters; A-Z/a-z allow ASCII letters; the apostrophe permits straight-apostrophe contractions; + means one or more consecutive allowed characters. The regular expression's brackets are not DataFrame selection syntax.

The output Series still has one entry per review, but each entry is now a list instead of text. A custom lower_list accepts that list, loops over strings, calls lower on each string, and returns a new lowercase list. Series.apply passes one cell at a time, so calling a string's lower directly on the list would use the wrong type.

### Sliding-window loop arguments

For N tokens, `range(N-2)` generates starting positions 0 through N-3; each tuple uses positions i,i+1,i+2. N-2 windows exist when N>=3. The range is empty for shorter input, naturally yielding an empty result list. Tuple order records language order; a set of three words would lose that order and cannot replace a trigram.

Build windows inside each review before combining them. Flattening all review tokens first would create fake windows that cross from one customer's final words to another customer's first words.

### explode and dropna: changing what a row represents

`hotels["trigrams"].explode()` takes each list-valued entry and emits one Series entry per list item. Its default keeps the originating index, so review labels repeat. Optional ignore_index=True would renumber labels but would not change the occurrence counts. An empty list creates a missing output entry; `.dropna()` removes it.

Before explode, len counts reviews. After explode/dropna, len counts trigram occurrences. This is a change of observational unit, just as grouping creates a different unit in Lecture 19. Counting the old row labels uniquely would answer how many reviews contributed, not how many trigrams occurred.

### value_counts arguments and output

`all_trigrams.value_counts(normalize=False, sort=True, ascending=False, dropna=True)` gives occurrence counts by trigram label, ranked most common first. Normalize=True divides each count by the number of counted occurrences. Dropna=True excludes missing values from the count/denominator. Sort=False would not request frequency ranking; ascending=True with sorting would put least frequent first.

The result is a Series with trigrams in its INDEX and counts/probabilities in its VALUES. After head(15), you have a subset of the probability mass, not generally a complete distribution summing to one. Plot(kind="bar",figsize=(12,4)) chooses a bar chart and a 12-by-4-inch figure; it does not calculate probabilities. Xticks(rotation=45) changes tick-label presentation. Title/ylabel/show label and display the result.

### Why Index.map and Series.apply are not interchangeable here

`tri_probs.index.map(check_for_prefix)` calls the function on each trigram label. `tri_probs.apply(check_for_prefix)` would pass each numeric probability instead, and slicing that float as trigram[:2] fails. A mask from all_trigrams describes individual occurrences indexed by original review labels, so it cannot simply be used as though it described the distinct trigram rows of tri_probs.

Map returns one Boolean per current index label. Use that aligned mask to select `candidate_trigrams = tri_probs[index_mask]`. Prefix is a tuple such as (the,room); trigram[:2] is also a tuple. Comparing it with a list containing the same words would not be the same equality check.

### Derive the conditional probabilities with numbers

Suppose the corpus contains 100 trigram occurrences, including (the,room,was) 6 times, (the,room,is) 3 times, and (the,room,had) once. Their overall probabilities are .06,.03,.01. They sum to .10 because only 10% of all occurrences have that prefix.

Among occurrences whose first two tokens are the room, there are ten observations. The next-word probabilities are 6/10=.6, 3/10=.3, 1/10=.1. Dividing the selected overall probabilities by their sum gives exactly the same result: [.06,.03,.01]/.10.

Normalization changes the denominator from all trigrams to all matching-prefix trigrams. It preserves relative likelihoods: was is twice as likely as is in either scale. It does not create evidence for words never observed after that prefix.

`candidate_trigrams.index[0][2]` gets the third token of the highest-ranked candidate label; `.iloc[0]` gets its numeric probability. First normalize ALL matching candidates, then display the top ten. Normalizing only those ten would condition additionally on their being in that displayed subset.

### Failure cases and useful extensions

If the prefix never appears, selected mass is zero and there is no observed conditional distribution. Return/report an empty result rather than dividing by zero or indexing a missing first entry. If all reviews are too short, the entire occurrence table is empty and the same reasoning applies earlier.

The tokenizer's ASCII/apostrophe choices, lowercasing, sentence-boundary removal, review lengths, and repeated boilerplate all influence the counts. This is a very simple empirical model, not an explanation of every aspect of modern language models. Backoff or smoothing can assign behavior for unseen contexts, and a held-out set can evaluate predictions beyond memorized training counts; these are useful extensions rather than implemented requirements in this lab.