# Study guide: Lectures 18–21 and Practice Quiz 5

**For every function’s purpose, input arguments, return/effects, small example, and course application, use the [function-by-function reference](FUNCTIONS_LECTURES_18_TO_21.md).**

**New to these concepts? Start with the [beginner walkthrough](BEGINNER_LECTURES_18_TO_21.md): terms introduced first, tiny examples, argument explanations, and results.**

**For argument-by-argument explanations, intermediate results, and line-by-line traces, read the [detailed tutorial](DETAILED_LECTURES_18_TO_21.md).**

This guide includes all three parts of Lecture 18, Lectures 19–21, and a worked Practice Quiz 5 A–G walkthrough. Every corresponding notebook has its notes at the bottom. The existing lecture summaries are retained and incorporated here. Practice Quiz 5's answer cells were blank when reviewed, so these are study explanations rather than personalized grading.

Code snippets use setup objects from the named notebook and paths relative to that notebook's folder. A method snippet belongs inside its class. The code blocks are separate teaching examples, not one program to run sequentially. Extensions explain useful boundary cases and do not establish actual exam coverage.

## How the ideas fit together

Think of this material as a data pipeline: **obtain records → inspect their structure → correct representations → connect related tables → create meaningful variables → summarize or predict**. A syntactically valid program can still answer the wrong question if the unit of a row, measurement units, or comparison boundaries are wrong.

- **Lecture 18a connects tables.** A merge attaches columns by matching identifiers; it does not align observations just because their row numbers match. Specify which table's rows to preserve, how many matches a key should have, and how overlapping columns should be named.
- **Lecture 18b makes the measurements usable.** A digit-looking string is still text. Inspect exact recorded forms, replace recoverable errors, parse numbers, and preserve genuinely missing information rather than treating it as zero.
- **Lecture 18c creates useful categories.** An apply function expresses a scalar rule; cut expresses numerical intervals. Boundary inclusion and missing-value behavior are part of the rule, not cosmetic details.
- **Lecture 19 changes the level of detail.** Grouping by driver makes one output per driver; grouping by race and constructor makes one per team-race. A mean, total, unique count, and row count describe different things. After aggregation, identifiers often live in the index.
- **Lecture 20 makes nested records tabular.** Decode text to Python, navigate one list/dictionary level at a time, and decide what one output row represents. An optional field, an empty list, null, and a missing key are distinct states.
- **Lecture 21 adds retrieval and updating.** A response is not yet its decoded data, and a linked URL is not yet a fetched object. A client can keep request state and cached results; separate transformation functions decide the row schema; trackers combine the two.
- **Lab 8 explains chains and reuse.** Each operation returns the input to the next. A returned table, a returned self, and a None result support different next steps. Super reuses a parent's behavior on the same instance.
- **Lab 9 turns counts into a predictor.** Tokenization and lowercase normalization define the categories, explode changes the observation unit, value_counts estimates frequencies, and renormalizing a prefix subset yields conditional next-word probabilities.

### Three questions to ask at every line

1. **What type is this now?** For example, response → dict → list of URLs → URL string → response → dict → row dict → DataFrame → grouped Series.
2. **What does one observation mean?** A review, a trigram occurrence, a candidate in a county, a player in a time class, and a whole state are not interchangeable denominators.
3. **What changes, and what is returned?** Column assignment changes a table, merge/concat normally return a table, a setter mutates an object, and a client fetch returns data or a failure value according to its contract.

The complete lecture chapters below provide syntax tables, exercise walkthroughs, and worked examples. The related-material chapters connect the same ideas to Labs 8–9 and Assignments 8–9(a–c). Lecture 22 vectorization and Assignment 10 are later material and are not silently included as part of Lectures 18–21.

## Contents

1. [Lecture 18a: merging](#section-18a)
2. [Lecture 18b: cleaning](#section-18b)
3. [Lecture 18c: recoding](#section-18c)
4. [Lecture 19: grouping and aggregation](#section-19)
5. [Lecture 20: JSON](#section-20)
6. [Lecture 21: APIs and client classes](#section-21)
7. [Practice Quiz 5: complete A–G walkthrough](#section-quiz5)
8. [Lab 8: method chaining and super](#related-lab8)
9. [Lab 9: trigram language model](#related-lab9)
10. [Assignment 8: cleaning, merging, recoding, aggregation](#related-assignment8)
11. [Assignment 9(a–c): JSON and cached API client](#related-assignment9)

<a id="section-18a"></a>

## 1. Lecture 18a: merging

Source: [lecture_18a_merging.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18a_merging.ipynb)

### Study summary: Lecture 18a — merging related tables

**Purpose:** attach information from another table by matching identifiers. First identify what one row represents in each table; this determines which keys make a valid match.

##### New tools

| Tool | Example | Meaning |
|---|---|---|
| `pd.merge` | `pd.merge(results, races, on="raceId", how="left")` | Match rows on a key and combine columns |
| `left`, `right` | `left=results, right=races` | Identify the two input tables |
| `how="left"` | Keep results as the primary table | Preserve every left row's information, repeating rows if it has multiple matches |
| `how="right"` | Keep races as the primary table | Preserve every right row's information |
| `on` | `on="raceId"` | Key shared by the input tables |
| Composite key | `on=["state", "county"]` | Require equality in every listed key column |
| `suffixes` | `suffixes=("_county", "_state")` | Disambiguate non-key columns with the same name |
| `.item()` | `race_info["year"].item()` | Extract a scalar only when the Series has exactly one element |

An entity relationship diagram shows which identifiers connect tables. In the F1 example, results identify races using `raceId`; races identify circuits using `circuitId`. Several results belong to one race, and several races can use one circuit.

##### Useful code block: combine results, races, and circuits

```python
race_details = races[["raceId", "year", "circuitId", "name"]]
joined = pd.merge(results, race_details, on="raceId", how="left")
joined = pd.merge(
    joined,
    circuits[["circuitId", "name", "location", "country"]],
    on="circuitId", how="left", suffixes=("", "_circuit")
)
```

Selecting columns before merging keeps only the information you need, but remember to retain the matching key. The suffix keeps the race name separate from the circuit name. An unmatched right-side value becomes missing; it does not erase a row retained by a left merge.

Merging matches **key values**, not current row positions. Stacking rows with concatenation is a different task: it adds observations instead of looking up matching attributes. Unequal row counts do not themselves forbid concatenation; the important question is whether stacking is the operation you intend.

##### Useful code block: matching counties correctly

```python
county_votes = pres_county[["state", "county", "current_votes"]]
candidate_votes = pd.merge(
    pres_candidates, county_votes,
    on=["state", "county"], how="left"
)
candidate_votes["vote_pct"] = (
    100 * candidate_votes["total_votes"] / candidate_votes["current_votes"]
)
```

`Washington County` occurs in several states. Matching only county names would attach unrelated states' totals and multiply rows. State plus county supplies the appropriate identity in this dataset.

##### Why a merge can add rows

A left merge does not promise the same number of output rows as the left table. If one left row's key matches two right rows, it appears twice. If a key occurs m times on the left and n times on the right, that key contributes m×n matched combinations.

Check `len`, `.shape`, and key uniqueness when the result is unexpectedly large. A state-level merge with Senate results can produce multiple rows for Georgia because the right table has multiple elections associated with that state. Changing the join type does not fix an insufficient key.

##### What all the exercises apply

1. **Navigate House tables:** take a candidate's district, query the district table, and calculate candidate votes divided by district votes. `.item()` is appropriate only after verifying one district row matched.
2. **Merge House tables:** join `district` and `current_votes` onto every candidate. Vote percentages within a district should sum to approximately 100 when the candidate totals cover the counted votes.
3. **County versus state totals:** merged totals get suffixes. Compute county total / state total, not the reverse. The aggregate `United States` row on the right does not appear unless some retained left row matches it.
4. **Left versus right:** keeping all presidential states includes states without governor races, whose governor values are missing. Keeping governor rows retains the 11 states with those races.
5. **Unexpected extra rows:** inspect Georgia's repeated Senate key; a one-to-many join repeats the state row.
6. **Composite county key:** compare the incorrect county-only join with the correct state/county join, then calculate candidate shares for Fulton County, Georgia.

##### Useful quiz extensions

`how="inner"` keeps matched keys; `how="outer"` also includes unmatched rows from either side. If keys use different names, `left_on="driverId", right_on="driverRef"` makes the correspondence explicit. For an expected many-results-to-one-race join, `validate="many_to_one"` can check that the right keys are unique.

Ask before every merge: **what is one row, what identifies it, which side must be kept, and how many matches should each row have?**

### Practice Quiz 5 connections: merging on the right key (E)

The earlier study summary above explains the lecture and all its exercises. This section applies those ideas to Practice Quiz 5. Its saved answer cells were blank when these notes were prepared; these are worked examples, not a review of attempted answers.

##### One state lookup, many county-candidate observations

The region table has one row per state/DC. The election table has one row per candidate per county. **State** connects them: every county-candidate row needs the region of its state. County is not a shared region-table key, and row positions are unrelated.

```python
df_votes = pd.read_csv("quiz_data/president_county_candidate.csv")
df_merged = pd.merge(df_votes, df_region, on="state", how="left")
df_merged = df_merged[["region", "state", "county", "candidate", "total_votes"]]
```

These paths are relative to the practice-quiz folder. `df_region` comes from its setup cell. Keeping the election table on the left preserves its observations. Select the exact required column order afterward rather than relying on a particular default column ordering. The returned DataFrame must be assigned; merge does not modify the inputs.

##### Useful checks

```python
assert df_region["state"].is_unique
assert len(df_merged) == len(df_votes)
print(df_merged["region"].isna().sum())
```

With unique right keys, this is a many-to-one merge and should preserve the left row count. An unexpectedly larger result suggests duplicate lookup keys. Missing region values indicate unmatched state names; inspect exact spellings and whitespace. Do not remove unmatched rows just to make a check pass.

**How it feeds F:** the merged table supplies the region needed for regional grouping. Question F says to reuse a merge from “question C,” but C concerns bike trips; the intended merge is **E**. This is a wording error in the practice notebook, not another dataset you must construct.

**Self-check:** why not group the region table itself to calculate vote averages? It contains state/region labels but no candidate or county vote observations. Merge first to attach those labels to the actual measurements.

---

<a id="section-18b"></a>

## 2. Lecture 18b: cleaning

Source: [lecture_18b_cleaning.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18b_cleaning.ipynb)

### Study summary: Lecture 18b — cleaning data

**Purpose:** make recorded values accurately represent the underlying information before calculating statistics. Looking numeric and being stored as numbers are different things.

##### New tools

| Tool | Example | Use |
|---|---|---|
| `.dtypes` | `df.dtypes` | Inspect the stored type of each column |
| `.rename` | `df.rename(columns={"votes": "total_votes"})` | Change column labels |
| String accessor `.str` | `df["alt"].str.isnumeric()` | Apply string operations to a Series |
| `.str.isnumeric()` | `s.str.isnumeric()` | Character-based numeric check, not a complete number parser |
| `pd.unique` | `pd.unique(s)` | Reveal exact recorded strings and unexpected codes |
| `.replace` | `s.replace({"twenty": 20, "": np.nan})` | Replace specified recorded values |
| `np.nan` | Store missing numeric information | Missing is different from zero |
| `pd.to_numeric` | `pd.to_numeric(s)` | Parse numeric strings into numeric values |
| `errors="coerce"` | `pd.to_numeric(s, errors="coerce")` | Convert unparseable entries to missing |
| `.isna()` | `s.isna()` | Identify missing entries |
| `.to_csv` | `df.to_csv("clean.csv", index=False)` | Save cleaned data without an extra index column |

##### Diagnose before converting

The circuits data's altitude column contains numbers stored as text, a negative value, and a missing-value marker. A displayed `"125"` can still be text. Checking `.dtypes` explains why a numeric mean may fail.

`"-7".isnumeric()` is false because the minus sign is not a numeric character. Decimal strings such as `"3.5"` also fail this test even though they are valid numbers. Missing and mixed-type entries complicate a string mask further. Use this method to investigate strings, not as a universal validity test for numbers.

##### Useful code block: inspect and convert known markers

```python
print(circuits.dtypes)
print(pd.unique(circuits["alt"]))
alt_clean = circuits["alt"].replace({r"\N": np.nan})
circuits["alt_numeric"] = pd.to_numeric(alt_clean)
print(circuits["alt_numeric"].mean())
```

`pd.to_numeric` parses valid negative strings itself. With its default error behavior, an unexpected bad entry stops conversion instead of being silently lost. A numeric Series can calculate means while skipping missing values by default; that changes the denominator to the number of observed values.

For the particular altitude data, `pd.to_numeric(circuits["alt"], errors="coerce")` can be a convenient shortcut after checking what will become missing. It is not an all-purpose cleaning strategy.

##### Useful code block: preserve recoverable values

```python
ages = df_survey["age"].replace({
    "twenty-one": "21", "twenty": "20",
    "twenty five": "25", "nineteen": "19", "": np.nan
})
df_survey["age_numeric"] = pd.to_numeric(ages)

votes = df_typed["votes_typed"].str.replace(",", "", regex=False)
votes = votes.replace("N/A", np.nan)
df_typed["votes_clean"] = pd.to_numeric(votes)
```

Coercing `"twenty-one"` or `"8,390"` directly would discard information you can recover. If the discarded values differ systematically from the others, the resulting mean can be misleading. Keep a new cleaned column when that helps you compare with the raw data.

##### Renaming, exact strings, and saving

```python
gov = gov.rename(columns={"votes": "total_votes"})
circuits["country"] = circuits["country"].replace("USA", "United States")
circuits.to_csv("f1_clean_data/circuits_final.csv", index=False)
check = pd.read_csv("f1_clean_data/circuits_final.csv")
print(check.shape, check.columns, check.dtypes)
```

`.rename` changes labels; `.replace` changes values. Keep the returned result unless using an in-place operation. Saving with the default index can create an unwanted `Unnamed: 0` column on reload. Saving to a separate cleaned file preserves access to the raw records.

##### What all the exercises apply

- **Re-reading the cleaned file:** verify column names, row count, and numeric types; do not assume an export perfectly preserved your intended layout.
- **Country replacement:** standardize equivalent labels such as USA/United States.
- **Survey ages:** map written-out numbers and blanks deliberately before conversion.
- **Election aggregate row:** exclude `United States` when calculating the mean over individual states and DC; otherwise the aggregate is counted as an extra observation.
- **Consistent headers:** rename governor votes before comparing tables.
- **Hidden characters:** inspect unique candidate strings; a value containing extra spaces does not equal the clean string. Replace the actual recorded forms. `.str.strip()` is a useful extension when surrounding whitespace is accidental.
- **Party codes:** inspect which candidate a code denotes. Do not assume a familiar-looking code has the expected meaning in this dataset.
- **Typed votes:** remove thousands separators and preserve genuinely missing votes, then merge with county records on both state and county to check values.
- **Clean export:** save without the index and read it back; the requested state table should have 51 rows and two columns.

**Pitfalls in the notebook:** one example creates `Uniform_Resource_Locator` but tries to rename `Uniform Resource Locator`; those strings differ, so the rename does not match. Prefer `.rename(columns=...)` over mutating `df.columns.values` directly. String operations apply to string-like data, not only one particular dtype name. To check missing values, use `.isna()` rather than `== np.nan`.

**Quiz extension:** explain which values a conversion would discard before using `errors="coerce"`, then show how to preserve recoverable values and count genuinely missing entries. A successful numeric conversion does not prove that the cleaned data are accurate.

### Practice Quiz 5 connections: inspect strings, replace deliberately, then calculate (C–D)

##### C: combine the rider filter with the string check

```python
bad_casual = trips.query(
    "rider_type == 'casual' and duration.str.isnumeric() == False"
)
bad_values = pd.unique(bad_casual["duration"])
print(bad_values)
```

The setup creates duration entries as strings. `.str.isnumeric()` checks characters, not whether float(...) could parse the string. `"15"` passes; `"-15"`, `"15.5"`, `"15 min"`, and `"1,000"` fail. This is exactly the check the question requests for whole-number minutes, even though negative/decimal strings can be numeric under a different definition.

Apply **both** conditions before extracting unique values. Otherwise you might include member-only corruptions or normal casual durations. `pd.unique` returns distinct recorded values, not their frequency counts. A loop checking the method object without calling `.isnumeric()` would not compute a Boolean mask.

##### D: use the supplied parallel replacement lists once

```python
inventory["count"] = inventory["count"].replace(corrupted, replacements)
inventory["count"] = pd.to_numeric(inventory["count"])
display(inventory)
print(inventory["count"].sum())
```

The lists correspond **by position**: corrupted[i] becomes replacements[i]. Use the supplied variables rather than hardcoding values from one randomized run. One replace call updates all listed forms and their repeated occurrences. Assign the Series back to the existing count column; do not create another DataFrame.

Replacement fixes known corruptions, while to_numeric parses the remaining digit strings and establishes a numeric dtype. Sum **after** conversion: summing strings can concatenate characters instead of adding numbers. `len(inventory)` counts records, not inventory units, and `.count()` counts nonmissing entries, not their total quantity.

Avoid `errors="coerce"` as a substitute for the given replacements: it would discard recoverable item counts and can make the total falsely low. If conversion still fails after the replacements, inspect the remaining data rather than hiding the problem.

**Self-check:** a clean-looking column such as `["2", "3"]` still needs numeric parsing before expecting its total to be 5. Conversely, nonnumeric as tested by isnumeric is not automatically an instruction to delete the row.

---

<a id="section-18c"></a>

## 3. Lecture 18c: recoding

Source: [lecture_18c_recoding.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18c_recoding.ipynb)

### Study summary: Lecture 18c — recoding variables

**Purpose:** turn existing measurements or categories into a more useful representation. Cleaning corrects recorded information; recoding creates a different representation for analysis. Keep the original variable when useful.

##### New tools and patterns

| Tool | Example | Use |
|---|---|---|
| Loop with branches | `if lat <= 0: ...` | Explicitly classify observations |
| Scalar function + Series `.apply` | `circuits["lat"].apply(check_hemisphere)` | Reuse one classification rule for every entry |
| `pd.cut` | `pd.cut(s, bins=edges, labels=names)` | Convert numeric measurements into interval categories |
| `right=True` | Default right-closed bins | Interval `(a, b]`: excludes a, includes b |
| `np.inf`, `-np.inf` | `[-np.inf, 45, 145, np.inf]` | Cover all finite values without guessing extrema |
| Dictionary lookup | `census_region["Georgia"]` | Convert a known key to its mapped category |
| Dictionary membership | `state in census_region` | Check whether a lookup is safe |
| `.replace(mapping)` | `states.replace(census_region)` | Replace known values, leaving unmatched values unchanged |
| `.value_counts()` | `df["category"].value_counts()` | Count observations in each category |

##### Three ways to implement the same rule

The hemisphere rule in this lecture is South for latitude <= 0 and North for latitude > 0. That is the exercise's convention for the equator.

```python
hemispheres = []
for lat in circuits["lat"]:
    if lat <= 0:
        hemispheres.append("South")
    else:
        hemispheres.append("North")
circuits["hemisphere_loop"] = hemispheres

def check_hemisphere(lat):
    if lat <= 0:
        return "South"
    return "North"

circuits["hemisphere_apply"] = circuits["lat"].apply(check_hemisphere)
circuits["hemisphere_cut"] = pd.cut(
    circuits["lat"], [-np.inf, 0, np.inf], labels=["South", "North"]
)
```

The loop makes the algorithm explicit; `.apply` packages a reusable scalar rule; `cut` states the numeric boundaries directly. The loop and apply examples assume latitude is valid and nonmissing. A missing float compares false to `<= 0`, so an unguarded else would incorrectly label it North; `cut` preserves missingness. Add a missing-value check if your data require it.

##### Useful code block: altitude groups and boundary checks

```python
circuits["altitude_group"] = pd.cut(
    circuits["alt_numeric"],
    bins=[-np.inf, 45, 145, np.inf],
    labels=["Low altitude", "Medium altitude", "High altitude"],
    right=True
)
```

45 is Low, 145 is Medium, and values greater than 145 are High. There must be one fewer labels than edges. Values outside the supplied intervals become missing, as do missing inputs.

With `bins=[0, 120, 400, 800]`, zero is excluded, negatives are excluded, and values above 800 are excluded. With `bins=[-90, 0, 90]`, latitude -90 is excluded. `include_lowest=True` can include the first finite left endpoint; infinite endpoints can cover all finite values, but do not validate whether an impossible latitude such as 100 is sensible.

##### Useful code block: dictionary-based categories with a fallback

```python
def get_region(state):
    if state in census_region:
        return census_region[state]
    return "Not a state"

pres_state["region"] = pres_state["state"].apply(get_region)
pres_state["region_2"] = pres_state["state"].replace(census_region)
```

For an unmapped `United States` row, the first result is `Not a state`; the second remains `United States`. They implement different fallback policies. A useful extension is `.map(mapping)`, which produces missing values for unmatched keys instead of leaving them unchanged.

##### What all the exercises apply

1. **Party loop:** classify DEM as Democratic, REP as Republican, and everything else as Other. This is many-to-one recoding.
2. **Party function:** implement the same rule with `.apply`, query disagreements between the two result columns, and count categories. Checking agreement verifies the implementations behave alike.
3. **County size:** use vote bins Small <= 10,000, Medium <= 100,000, and Large above that. A first edge of zero excludes zero votes; starting at `-np.inf` includes them. Inspect missing results rather than assuming every row was classified.
4. **Regions:** look up state names, handle the aggregate row explicitly, and compare custom fallback behavior with `.replace`.
5. **House margins:** select winners, merge district vote totals, calculate `win_pct`, then cut at 55 and 65 into Close, Comfortable, and Landslide. Inspect a missing result's inputs: undefined percentages cannot be repaired by relabeling them.
6. **Census divisions:** apply a state-to-division lookup to every county, query specific divisions, count rows, and inspect the first ten New England counties. State names repeat because one row represents a county, not a state.

**Pitfalls:** the provided altitude exercise stores altitude labels in a column called `hemisphere`; use a distinct descriptive name such as `altitude_group` so you do not overwrite the geographic category. Call `.apply(check_hemisphere)`, not `.apply(check_hemisphere())`. The function must return its label; printing it is not enough.

**Quiz extension:** trace inputs exactly on every boundary and outside the range. These are the cases that distinguish `>`, `>=`, and the interval settings.

### Practice Quiz 5 connections: the same categories by apply and cut (G)

The quiz requires both methods. One is not a replacement for the other in your submission. The rule is Low for mpg <=20, Medium for 20<mpg<=34, and High for mpg>34.

```python
def mileage_group(mpg):
    if pd.isna(mpg):
        return None
    if mpg <= 20:
        return "Low mileage"
    if mpg <= 34:
        return "Medium mileage"
    return "High mileage"

df_cars = pd.read_csv("quiz_data/features.csv")
df_cars["mileage_apply"] = df_cars["mpg"].apply(mileage_group)
df_cars["mileage_cut"] = pd.cut(
    df_cars["mpg"],
    bins=[-np.inf, 20, 34, np.inf],
    labels=["Low mileage", "Medium mileage", "High mileage"],
    right=True
)
```

Import pandas as pd and numpy as np. The file path here is relative to the practice-quiz folder. The second if can simply test <=34 because the first already returned for everything <=20. Supply the function object to apply, not `mileage_group()`.

`right=True` describes (-infinity,20], (20,34], and (34,infinity]. Thus exactly 20 is Low and exactly 34 is Medium. Infinite outer edges cover all finite values without guessing the dataset minimum or maximum. The number of labels must equal the number of intervals (one fewer than edges).

The missing-value guard is a useful extension: without it, a floating missing value fails both comparisons and falls into High. Cut keeps missing inputs missing. The original practice data have usable mpg values, but the guard keeps the intended rule clear.

##### Check agreement and boundaries

```python
observed = df_cars["mpg"].notna()
assert (df_cars.loc[observed, "mileage_apply"]
        == df_cars.loc[observed, "mileage_cut"]).all()
print(df_cars["mileage_cut"].value_counts())
```

Use `.all()` to reduce a Series of comparison results to one Boolean. Do not use a plain if on an entire Boolean Series. Manually trace 20, 20.1, 34, and 34.1: Low, Medium, Medium, High. The .apply column contains returned labels while cut creates a categorical Series; matching category values does not require identical dtypes.

---

<a id="section-19"></a>

## 4. Lecture 19: grouping and aggregation

Source: [Lecture19.ipynb](Lecture_19_grouping_aggregating/Lecture19.ipynb)

### Study summary: Lecture 19 — grouping and aggregating

**Purpose:** summarize observations by group, rank those summaries, and attach group-level information back to individual rows. Always identify the unit of a row before and after aggregation.

##### New tools

| Tool | Example | Output / meaning |
|---|---|---|
| `.groupby` | `df.groupby("driverId")` | A GroupBy object describing groups |
| Select one grouped column | `groups["points"]` | SeriesGroupBy |
| Grouped `.mean` | `groups["points"].mean()` | Series with one mean per group |
| `.agg` with function names | `s.agg(["mean", "std", "min", "max"])` | Several summary statistics |
| `.agg` with a dict | `df.agg({"A": ["sum", "min"], "B": ["max"]})` | Different summaries by column |
| Named grouped aggregation | `.agg(mean_points=("points", "mean"))` | Names an output column and specifies its input and operation |
| Function object | `.agg(appearances=("points", len))` | Calls a supplied function on each grouped Series |
| Several group keys | `.groupby(["raceId", "constructorId"])` | One group per distinct key combination |
| `axis="columns"` | `df.agg("mean", axis="columns")` | Summarizes across columns separately for each row |
| Grouped merge | `pd.merge(df, summary, on="driverId", how="left")` | Attaches a group's statistics to each detailed row |

##### Useful code block: rank mean points by driver

```python
top_five = (df_results.groupby("driverId")["points"]
            .mean()
            .sort_values(ascending=False)
            .iloc[:5])
```

The chain goes DataFrame → DataFrameGroupBy → SeriesGroupBy → Series → Series → Series. The output index contains **driver IDs**, not consecutive rank numbers. `.iloc[0]` means the first result by position; `.loc[driver_id]` means that particular driver's result. To get driver names, merge the ID with the drivers table.

`.groupby` alone does not compute the desired summary: choose which measurements and which operations. This “split, apply, combine” process splits rows into groups, applies a summary to each group, and combines those results.

##### Useful code block: several named summaries

```python
drivers_agg = (df_results.groupby("driverId")
    .agg(mean_points=("points", "mean"),
         sd_points=("points", "std"),
         min_points=("points", "min"),
         max_points=("points", "max"),
         appearances=("points", len)))
```

Each keyword is the new column name. Each tuple gives the input column and summary function. `"mean"` is a recognized operation name; `len` is the actual built-in function. A custom `count_unique(col)` must likewise be passed as a function object, not as the invented string `"count_unique"` and not called with empty parentheses.

For the grouped version, the result is a DataFrame whose ordinary columns are the named statistics and whose index is driverId. The ungrouped `df.agg(new_name=(column, operation), ...)` examples in this notebook have a different layout: the output names label rows and the source columns remain columns. Inspect `.index`, `.columns`, and `type` rather than assuming every form of `.agg` has one output shape.

##### Missing values and counting

`len(group)` and group `.size()` count rows, including those with missing measurements. `.count()` counts nonmissing entries in the selected column. `.nunique()` normally excludes missing values, while `len(pd.unique(s))` can count a missing entry as one distinct value. Choose the statistic that matches the question.

Pandas `.std()` uses a sample standard deviation by default; a one-observation group has missing sample standard deviation. NumPy `np.std` in the earlier lab uses a different default denominator. A mean or sum across groups may give different conclusions because a driver with more appearances has more opportunities to earn points.

##### Useful code block: multiple keys and a filtered population

```python
teamrace_agg = (df_results.query("raceId >= 500")
    .groupby(["raceId", "constructorId"])
    .agg(mean_points=("points", "mean"),
         cars_entered=("points", len)))
```

One row now represents a constructor in a particular race. The result has a MultiIndex containing the two identifiers. Filter **before** aggregation when only those observations should contribute; filter **after** aggregation when the condition concerns a computed statistic.

##### Useful code block: merge summaries back to observations

```python
merged = pd.merge(df_results, drivers_agg, on="driverId", how="left")
merged["above_driver_average"] = merged["points"] - merged["mean_points"]

team_summary = teamrace_agg.reset_index()
with_teams = pd.merge(
    df_results, team_summary,
    on=["raceId", "constructorId"], how="left"
)
```

The summary key can be an appropriately named index level, as the notebook demonstrates. Resetting the index makes the matching keys ordinary columns and is often easier to inspect. Since the team summary was filtered to race IDs >= 500, earlier detailed rows have no summary match and get missing summary values.

##### What all the exercises apply

- **Per-race summaries:** group by `raceId` and aggregate mean laps and mean points. One output row is one race.
- **Constructor ranking:** group by `constructorId`, compute mean points, and sort descending.
- **Scatter plot after merging:** put a driver's mean points on x and an individual result's points on y. A vertical difference reflects one result's deviation from that driver's mean.
- **Team-race merge:** match on both raceId and constructorId. Using constructorId alone attaches summaries from other races and multiplies rows.

**Other reusable ideas:** `zip` pairs corresponding elements lazily and its iterator is consumed; `range` represents a sequence without storing every integer but can be iterated again. Printing either is not the same as enumerating its values. GroupBy similarly needs an operation to produce the table you want.

**Quiz extensions:** distinguish row counts from nonmissing counts, totals from averages, the first sorted position from an identifier label, and statistics calculated before versus after filtering. If you want five whole summary rows, sort the summary DataFrame rather than only a detached column.

### Practice Quiz 5 connections: what a regional average actually averages (F)

Question F uses the election-region merge from **E**, despite its text referring to C. The required population is Howie Hawkins's county-candidate rows, grouped by region.

```python
df_hawkins = df_merged.query("candidate == 'Howie Hawkins'")
regional_mean = df_hawkins.groupby("region")["total_votes"].mean()
print(regional_mean)
```

Use the exact candidate spelling. Filtering first prevents other candidates' votes contributing to the mean. Grouping by candidate instead would combine regions. The output is a Series: its index labels are regions and its entries are the mean total_votes per retained county-candidate row within that region.

**This is not mean votes per state.** If one state contributes more counties, it contributes more observations to this average. To ask a different question about state totals, you would first group by state and region, sum county votes, then average those state totals by region. That extra step changes the statistic and is not requested here.

##### Equivalent named aggregation

```python
regional_summary = (df_hawkins.groupby("region")
    .agg(mean_votes=("total_votes", "mean"),
         total_votes=("total_votes", "sum"),
         observations=("total_votes", "size")))
```

Now the result is a DataFrame with three ordinary columns and one row per region. The original question needs only the mean; the additional summaries can help you understand the difference among average, total, and number of rows.

##### Targeted reminders

- `.mean` is the callable method; `.mean()` calculates the result. `groups["total_votes"]` alone is still a GroupBy selection.
- When providing a function to agg, pass it without calling it, e.g. `len`, or use a recognized string operation such as `"mean"`.
- `.loc["Midwest"]` retrieves the Midwest entry. `.iloc[0]` retrieves the first position, whose label you should not assume.
- `nunique` counts different values, count counts nonmissing measurements, and size counts rows. None is a replacement for vote totals.
- Inspect missing region values before grouping: the default grouping excludes missing keys, so an unsuccessful merge can silently lose observations from the reported summaries.

**Self-check:** if a group contains county values 10, 20, and 90, mean is 40, sum is 120, and number of observations is 3. Pick the operation by the question's meaning, not by which answer looks plausible.

---

<a id="section-20"></a>

## 5. Lecture 20: JSON

Source: [Lecture20_JSON.ipynb](Lecture_20_JSON/Lecture20_JSON.ipynb)

### Study summary: Lecture 20 — JSON, nested data, and DataFrames

**Purpose:** turn structured text into Python objects, navigate nested dictionaries and lists, handle absent information, and choose a useful row structure for tabular analysis. This lecture reads already downloaded API responses; it does not yet require making live web requests.

##### JSON and Python equivalents

| JSON | Python after parsing |
|---|---|
| Object `{...}` | `dict` |
| Array `[...]` | `list` |
| String | `str` |
| Number | Usually `int` or `float` |
| `true`, `false`, `null` | `True`, `False`, `None` |

JSON is a text format, not a Python dictionary. JSON requires double-quoted strings and keys, lowercase Boolean/null literals, and no ordinary Python comments or trailing commas.

##### New functions and methods

| Tool | Example | Use |
|---|---|---|
| `json.loads` | `player = json.loads(player_text)` | JSON string → Python object |
| `json.dumps` | `text = json.dumps(player, indent=4)` | Python object → JSON string |
| `json.load` | `player = json.load(file)` | Read JSON from an open file into Python |
| `json.dump` | `json.dump(player, file, indent=4)` | Write JSON to an open file |
| `open` | `open(path, "r", encoding="utf-8")` | Open a file for reading; `"w"` opens for writing |
| `with` | `with open(...) as file:` | Close the file when the block ends, including on errors |
| File `.read()` | `text = file.read()` | Read file contents as a string |
| `.keys()` | `stats.keys()` | Inspect the current dictionary level's keys |
| `.get()` | `stats.get("chess_daily", {})` | Return a value or a default if a key is absent |
| `in` | `"accuracies" in game` | Check whether a dictionary key exists |
| `pd.DataFrame` | `pd.DataFrame(rows)` | List of row dictionaries → table |
| `pd.to_datetime` | `pd.to_datetime(s, unit="s")` | Unix seconds → date/time values |
| `.astype` | `df["points"].astype(float)` | Explicit conversion when values are valid |
| `.isna().sum()` | `df["forename"].isna().sum()` | Count unmatched or otherwise missing values |

The `s` in loads/dumps means **string**. The functions without `s` receive a file object, not a path string.

##### Useful code block: loading, saving, and checking types

```python
with open("chess_raw_data/stats_hikaru.json", "r", encoding="utf-8") as file:
    stats = json.load(file)

print(type(stats), stats.keys())
print(stats["chess_blitz"]["last"]["rating"])

with open("my_players.json", "w", encoding="utf-8") as file:
    json.dump({"favorite": "Hikaru"}, file, indent=4)
```

Writing with `"w"` replaces the destination's existing contents, so choose the output path deliberately. `indent` only affects readability. `file.closed` is true after the with block; the loaded dictionary remains available.

`json.loads` raises `json.JSONDecodeError` on invalid JSON. Integer Python dictionary keys become strings in JSON, so a JSON round trip does not necessarily preserve every Python type exactly.

##### Navigating nested structure

```python
archive["games"][0]["white"]["username"]
stats["chess_blitz"]["record"]["win"]
```

Read left to right: dictionary key → list index → dictionary key → dictionary key. Use `type`, `.keys()`, `len`, and small slices while exploring. `len(dict)` counts keys at that level; `len(list)` counts list elements. Not every value in the same outer dictionary must have the same type.

##### Useful code block: absent keys without crashing

```python
for time_control in ["chess_bullet", "chess_blitz", "chess_rapid", "chess_daily"]:
    if time_control in stats:
        print(time_control, stats[time_control]["last"]["rating"])
    else:
        print(time_control, "never played")

accuracy = game.get("accuracies", {}).get("white")
```

Indexing an absent key with `[...]` raises `KeyError`. `.get(key)` defaults to `None`; providing `{}` as the fallback supports another dictionary `.get`. This last example assumes an existing `accuracies` value is a dictionary. A present key whose value is explicitly `None` is a different case and does not use the missing-key default.

Putting one `try/except` around the whole loop stops that loop at the first error. Checking each record individually lets later records continue.

##### Useful code block: one row per game

```python
def game_to_row(game):
    accuracies = game.get("accuracies", {})
    return {
        "url": game["url"],
        "end_time": game["end_time"],
        "time_class": game["time_class"],
        "white_username": game["white"]["username"],
        "white_rating": game["white"]["rating"],
        "white_result": game["white"]["result"],
        "white_accuracy": accuracies.get("white"),
        "black_username": game["black"]["username"],
        "black_rating": game["black"]["rating"],
        "black_result": game["black"]["result"],
        "black_accuracy": accuracies.get("black"),
    }

rows = []
for game in archive["games"]:
    rows.append(game_to_row(game))
df_games = pd.DataFrame(rows)
df_games["end_time"] = pd.to_datetime(df_games["end_time"], unit="s")
print(df_games["time_class"].value_counts())
```

Every dictionary in `rows` becomes one observation, and its keys become columns. Choose this unit deliberately. `pd.DataFrame([profile])` makes one profile one row; `pd.DataFrame(profile)` can fail for all-scalar dictionaries or use list-valued entries to determine an unintended row count. Wrapping the dict is significant.

For player statistics, the lecture instead chooses **one row per player per time control**. `stats_to_rows` extracts current rating, best rating, rating date, uncertainty, wins, losses, and draws into a list of row dictionaries. Combining the returned lists across players creates one rectangular table. `all_rows.extend(new_rows)` is an equivalent useful way to add each returned row; `.append(new_rows)` would create a nested list.

After flattening, earlier Pandas tools apply: add games and win percentages, group by time class, aggregate mean ratings and total games, query Blitz players, sort, and draw a horizontal bar plot. `unit="s"` matters because Unix timestamps here count seconds, not the default date-time unit.

##### What all the exercises apply

1. **Inspect an archive:** load a file using the lowercased username, check outer keys, count `archive["games"]`, and navigate the first game's white username and black rating.
2. **Missing accuracies:** loop over games and increment a counter when `"accuracies" not in game`. Count missing keys rather than assuming every record has identical structure.
3. **Flatten games:** use the function pattern above, preserve absent accuracies as `None`, convert timestamps, show five rows, and count time classes.
4. **F1 nested response:** follow `f1_race["MRData"]["RaceTable"]["Races"][0]`, then iterate `race["Results"]`. Extract driver and constructor IDs from their nested dictionaries. Convert grid/position to integers and points to floats because this API stores them as strings.
5. **Combine JSON and CSV:** rename API `driverId` to `driverRef`, left-merge driver names/nationality from the CSV, and count missing names. A driver absent from an older CSV is a legitimate unmatched record, not necessarily a broken merge.

**Quiz extensions:** trace the type at each nesting level; distinguish an absent key from an empty list or a null value; explain why a list of dictionaries is a natural table input; and combine JSON extraction with cleaning, merging, and grouping. If a denominator such as games played can be zero, decide how to represent the undefined percentage.

### Practice Quiz 5 connections: a nested URL is a string, not the linked record (A–B)

Lecture 20 explains how to navigate dictionaries/lists. Lecture 21 adds the step of fetching dictionaries that are linked by URL. Keep the stages separate.

```python
planet = response_planet.json()
resident_urls = planet["residents"]
for resident_url in resident_urls:
    response_person = requests.get(resident_url, headers=HEADERS)
    if response_person.status_code != 200:
        continue
    person = response_person.json()
    print(person["name"])
```

Types: response object → dictionary → list of URL strings → one URL string → another response → another dictionary → name string. `planet["residents"][0]` gives a URL, not the first resident's name. The quiz setup substitutes saved responses for HTTP calls, so this process works offline once setup has run.

##### B: follow a person's first film URL

```python
person = self.get_json(url)
first_film = self.get_json(person["films"][0])
row = {"name": person["name"],
       "gender": person["gender"],
       "birth_year": person["birth_year"],
       "num_films": len(person["films"]),
       "first_film": first_film["title"]}
df_new = pd.DataFrame([row])
```

This is an extract from add_person; check that person and first_film are not None before indexing them. One row represents one person. Wrap the dictionary in a list so Pandas gets a list of rows; `pd.DataFrame(row)` with all scalar values does not express that structure. First means element zero in the supplied list, not the earliest film after an independent date sort.

##### Distinguish the JSON functions

| Input | Convert using |
|---|---|
| Open JSON file | `json.load(file)` |
| JSON text string | `json.loads(text)` |
| Requests response | `response.json()` |
| Python object to JSON text | `json.dumps(data)` |
| Python object to open output file | `json.dump(data, file)` |

Response status is an attribute, `response.status_code`; JSON decoding is a method call, `response.json()`. Missing parentheses would pass around the decoder method instead of the data. This connects to your earlier Quiz 4 missing-getter-parentheses mistake.

**Boundary cases:** an empty residents list should yield an empty names list. A missing key, an empty list, a failed request returning None, and an explicitly null value are different states. `.get("residents", [])` handles an absent key, but does not replace an existing None value with a list.

---

<a id="section-21"></a>

## 6. Lecture 21: APIs and client classes

Source: [Lecture21_APIs.ipynb](Lecture_21_APIs/Lecture21_APIs.ipynb)

### Study summary: Lecture 21 — APIs, client classes, caching, and updating data

**Purpose:** obtain JSON from another program, inspect the response, turn nested data into rows, and update a stored table. The lecture combines OOP from 14–16 with data work from 18–20.

#### Functions, methods, and useful attributes

| Tool | Example | What it does / returns |
|---|---|---|
| `requests.get` | `requests.get(url, headers=HEADERS)` | Performs a request; returns a response object |
| `.status_code` | `response.status_code` | Numeric response status; attribute, no parentheses |
| Response `.json()` | `data = response.json()` | Decodes the response body to Python data |
| Headers dictionary | `{"User-Agent": "course study client"}` | Identifies the requesting program |
| `time.sleep` | `time.sleep(0.5)` | Pauses execution; not a request or cache operation |
| `time.time` | `start = time.time()` | Returns time in seconds for an elapsed-time comparison |
| Cache lookup | `if url in self.cache:` | Checks URL keys before fetching again |
| `use_cache=False` | `client.get_stats(name, use_cache=False)` | Forces a fresh fetch in the lecture client |
| `pd.concat` | `pd.concat([old, new], ignore_index=True)` | Stacks observations and returns a table |
| `.drop_duplicates` | `df.drop_duplicates(subset="url")` | Keeps one row per game URL (first by default) |
| `.astype(str)` | `df["time_control"].astype(str)` | Makes storage types consistent across sources |
| `.max()` | `df["end_time"].max()` | Most recent timestamp after date conversion |
| Timestamp components | `latest.year`, `latest.month` | Extract date components for archive paths |
| `:02d` | `f"{month:02d}"` | Pads an integer month to two digits |
| `.value_counts(normalize=True)` | `s.value_counts(normalize=True)` | Category fractions; multiply by 100 for percentages |
| `try` / `except KeyError` | Handle incomplete nested stats | Skip or report incomplete records deliberately |

#### 1. URL, response, status, and parsed JSON are different objects

A URL combines a shared base with a path. The ChessComClient accepts a path such as `/player/hikaru/stats` and builds the full URL; the quiz's SwapiClient accepts an already complete URL. Do not prepend a base twice. Query parameters after `?`, such as `limit=100&offset=0`, control which slice of data an endpoint returns.

```python
HEADERS = {"User-Agent": "DATASCI185 study notebook"}
response = requests.get(url, headers=HEADERS)
if response.status_code == 200:
    data = response.json()
else:
    print(response.status_code, url)
```

The variable url is text, response is a response object, and data is decoded Python data (usually a dictionary or list here). `response.json` without parentheses is a method object. JSON can describe an error too, so decoding JSON alone does not prove the request succeeded.

In the course examples, 200 is success, 404 indicates missing data/path, 429 means too many requests, and 5xx indicates a server error. These meanings explain response handling; the guide does not claim any particular live account currently returns a fixed status. Non-200 response handling is distinct from a network exception that prevents a response from arriving, and a 200 response can still contain invalid JSON.

**Extension:** a real reusable fetch routine can set a timeout and handle request/decoding exceptions. The course cache stand-ins simulate statuses and JSON, not every possible network failure. No live requests are needed to study the supplied cached examples.

#### 2. Cache values and request counts

The cache maps full URL strings to decoded answers. On a hit, return the stored value before making a request. On a miss, request it, count the request, pause as configured, check its status, then cache a successful decoded answer.

```python
def get_json(self, path, use_cache=True):
    url = self.BASE_URL + path
    if use_cache and url in self.cache:
        return self.cache[url]
    response = requests.get(url, headers=self.headers)
    self.num_requests += 1
    time.sleep(self.sleep_seconds)
    if response.status_code != 200:
        print(response.status_code, url)
        return None
    self.cache[url] = response.json()
    return self.cache[url]
```

This method belongs in ChessComClient. A successful response counts, and a 404 response also counts because an actual call occurred. A cache hit does not. `use_cache=False` bypasses lookup but still stores the latest successful answer. The cache's dictionary length counts distinct stored URLs, not total requests. Repeated refreshes can increase request count while leaving cache length unchanged.

Each client's headers, pause, cache, and counter are instance state; BASE_URL is shared class state. `get_profile` and `get_stats` build lowercase paths and delegate to get_json. `save_cache` serializes the cache with json.dump; load_cache replaces it with json.load. Loading cached answers does not mean the current client made all those requests.

Caching trades freshness for reuse. Calling a cached route repeatedly cannot establish that the remote value has not changed. A half-second pause is the lecture's teaching setting, not a guarantee of compliance with every service's current limits.

#### 3. Composition: requesting, converting, and tracking

| Component | Responsibility |
|---|---|
| `ChessComClient` | Fetch or reuse data |
| `stats_to_rows(username, stats)` | Convert nested stats into row dictionaries |
| `RatingsTracker` | Hold a table and combine those components to update it |

The tracker **has a** client; it does not need to inherit from it. Add_player checks duplicate usernames, obtains stats, stops on None, converts them to rows, and assigns the concat result back to self.ratings. It mutates the tracker and returns None, so do not write `tracker = tracker.add_player(...)`.

Refresh obtains fresh stats for each tracked player, builds a new table, merges old/new ratings on **username and time_class**, and computes rating_after minus rating_before. Username alone is insufficient: one player has several time-control rows. Suffixes identify the before/after columns. Refresh returns the comparison and replaces self.ratings with the new snapshot.

**Important limit of the original implementation:** a partially unsuccessful refresh can omit failed players from the replacement table. The comparison retains their old keys with missing after values, but self.ratings is still replaced with the successful rows. A future application that must retain last-known values needs an explicit failure policy. Similarly, get_ratings returns the current table directly, not a protective copy.

#### 4. All exercise applications

##### Exercise 1: add an archive method through inheritance

```python
class MyChessComClient(ChessComClient):
    def get_games(self, username, year, month, use_cache=True):
        path = f"/player/{username.lower()}/games/{year}/{month:02d}"
        return self.get_json(path, use_cache)
```

No new initializer is needed: inherit the parent's initialized state. The path must include lowercase username and zero-padded month. Omitting return would discard the dictionary obtained by get_json.

##### Exercise 2: add new games and remove duplicates

Read df_old, convert Unix-second end_time values to timestamps, and obtain latest_game with max. Query its archive month and, under the exercise's stated rule, today's archive month if different. Flatten game dictionaries with game_to_row, convert new end_time, and convert old time_control to text before combining.

```python
df_old["end_time"] = pd.to_datetime(df_old["end_time"], unit="s")
latest_game = df_old["end_time"].max()
df_old["time_control"] = df_old["time_control"].astype(str)
df_new["end_time"] = pd.to_datetime(df_new["end_time"], unit="s")
df_all = (pd.concat([df_old, df_new], ignore_index=True)
          .drop_duplicates(subset="url")
          .reset_index(drop=True))
print(len(df_all) - len(df_old))
```

Here df_new is the table already built from requested game dictionaries. A URL identifies a game; duplicate timestamps alone are not a reliable game ID. With default keep="first", concatenating old first preserves the old record when the same URL reappears. Use a different keep rule only if the intended update should replace existing details.

The original exercise cell explicitly says its February 2023 fetch is an illustration, not a complete solution: it does not by itself update the latest-game months. Fetching latest month and current month also does not cover intermediate months across a long gap. A general updater would iterate all relevant (year, month) pairs, and compare pairs rather than month numbers alone. The exercise's direct pd.Timestamp.today() uses the machine's local time; if timezone matters, make the intended zone explicit.

##### Exercise 3: recode results from your player's perspective

```python
def group_result(result):
    if result == "win":
        return "win"
    if result in ["agreed", "repetition", "stalemate", "insufficient",
                  "50move", "timevsinsufficient"]:
        return "draw"
    return "loss"

df_white = df_all[df_all["white_username"] == username].copy()
df_black = df_all[df_all["black_username"] == username].copy()
df_white["my_result"] = df_white["white_result"].apply(group_result)
df_black["my_result"] = df_black["black_result"].apply(group_result)
print((100 * df_white["my_result"].value_counts(normalize=True)).round(1))
```

Use black_result when your player is black; the white player's outcome is not always your player's outcome. The fallback loss is the exercise's specified coding rule, not a universal interpretation of arbitrary future API codes. Exact username matching matters. Copy creates a distinct table for adding derived columns. A missing category need not appear in value_counts output; it does not mean the label is invalid.

##### Exercise 4: sample GMs, handle incomplete records, aggregate

Load titled_GM.json, select its players list, and use the supplied seeded random.sample without replacement. For each GM, fetch stats: count failed requests as skipped, and catch KeyError around conversion of incomplete nested stats. Add each returned **row** to all_rows with extend or list addition; append of an entire row-list would add an unwanted nested list.

```python
all_rows = []
num_skipped = 0
for gm in gm_sample:
    stats = my_client.get_stats(gm)
    if stats is None:
        num_skipped += 1
        continue
    try:
        rows = stats_to_rows(gm, stats)
    except KeyError:
        num_skipped += 1
        continue
    all_rows.extend(rows)
df_gm_ratings = pd.DataFrame(all_rows)
gm_agg = (df_gm_ratings.groupby("time_class")
    .agg(players=("username", "size"), mean_rating=("rating", "mean"))
    .round(1))
top_blitz = (df_gm_ratings.query("time_class == 'blitz'")
             .sort_values("rating", ascending=False).iloc[:5])
```

This follows the supplied nonempty-table exercise. If every request fails, constructing a table from an empty list produces no named columns; handle that before groupby in a general application. One row is one GM/time-class combination, so count rows within a time class and nunique usernames for the overall number of distinct GMs. Use gm as the loop variable so you do not overwrite the selected-player username.

##### Exercise 5: optional streaming platforms

Subclass MyChessComClient. Fetch a profile and return None for failure. Otherwise loop over `profile.get("streaming_platforms", [])`, appending each dictionary's type. A valid nonstreamer gives an empty list, distinct from request failure None. Across GMs, extend the combined list with each returned list, then value_counts ranks platforms. A person on two platforms contributes twice across the counts. Check the counts are nonempty before taking index[0] or index[-1]. Plot with `plt.barh(platform_counts.index, platform_counts.values)` and label the quantity being counted.

##### Exercises 6–7: pagination and nested flattening

The F1 response stores page metadata under MRData and the races under RaceTable/Races. Convert metadata total from text to integer before comparing it with an offset. A race count is different from the number of Results entries across those races.

```python
def get_season_results(season):
    pages = []
    offset, total = 0, 1
    while offset < total:
        url = (f"https://api.jolpi.ca/ergast/f1/{season}/results.json"
               f"?limit=100&offset={offset}")
        response = requests.get(url, headers=HEADERS)
        if response.status_code != 200:
            raise RuntimeError(f"status {response.status_code} for {url}")
        page = response.json()
        pages.append(page)
        total = int(page["MRData"]["total"])
        offset += 100
        time.sleep(0.5)
    return pages
```

The fixed step matches the exercise's page size of 100. For a generic client, use the actual returned page limit rather than assuming every service honors the same request. Iterate **page → race → result**, because one race can be split across pages. Each result becomes one row with race context and driver/constructor IDs. Convert round/grid/position to int and points to float before grouping constructor points with sum and sorting descending. Mean points answers a different question. The repository's f1_cache.json supports an offline version of these same pages.

#### 5. Quiz 5 A–B: request linked records and keep return values

A planet's residents field is a list of URL strings, not embedded people. Fetch the planet, then fetch each resident URL and append the decoded name in original order. A return statement inside that loop would stop after the first resident. An empty residents list should produce an empty list.

SwapiClient in B has a counter but **no cache**. Each add_person calls self.get_json for the person and again for their first film. Two additions therefore count four requests, including repeated film requests. Using requests.get directly inside add_person would bypass the client's counter. Return `pd.concat([df, pd.DataFrame([row])], ignore_index=True)` and assign that returned table in the caller. Concat does not update df automatically.

**Common reminders from your earlier work:** call response.json() to get data, but pass a transformation function without parentheses to apply. A completed operation that returns a table needs its result retained. Follow the actual requested rule before adding extra behavior such as caching, which would change Quiz 5 B's expected request count.

---

<a id="section-quiz5"></a>

## 7. Practice Quiz 5: complete A–G walkthrough

Source: [practice_quiz_5.ipynb](_quizzes/practice_quiz_5/practice_quiz_5.ipynb)

### Study summary: Practice Quiz 5 — A–G explained

These are worked practice notes. The saved answer cells were blank when reviewed, so there are no personal mistakes to grade yet. Original questions, setup, and answers are preserved. Run setup first: it imports the libraries and replaces requests.get with saved SWAPI responses. The example paths in this section are relative to the practice-quiz folder.

| Question | Main lectures | Core operation |
|---|---|---|
| A | 20–21 | Request JSON, then follow each resident URL |
| B | 20–21 plus OOP | A counter-owning client builds and returns person rows |
| C | 18b | Filter casual riders with nonnumeric duration strings |
| D | 18b | Parallel replacement lists, numeric parsing, total |
| E | 18a | Attach regions to county-candidate observations |
| F | 19 | Filter one candidate, average county observations by region |
| G | 18c | Recode with both apply and cut |

#### A: request a planet and follow links

```python
response_planet = requests.get(planet_url, headers=HEADERS)
status_planet = response_planet.status_code
planet = response_planet.json()
```

The response is not yet the planet dictionary until json() is called. In general check status before using a successful-data schema; this setup supplies valid selected planet URLs.

```python
def get_resident_names(url):
    response = requests.get(url, headers=HEADERS)
    if response.status_code != 200:
        return None
    planet = response.json()
    names = []
    for resident_url in planet["residents"]:
        resident_response = requests.get(resident_url, headers=HEADERS)
        if resident_response.status_code != 200:
            return None
        names.append(resident_response.json()["name"])
    return names
```

Names are appended in the planet's list order. The supplied fixed Emory Quad gives Luke Skywalker then Anakin Skywalker. The failure policy here is to return None if any required fetch fails; returning a partial list would silently imply completeness. The valid input tests do not require choosing a new failure policy. For an empty residents list, return [] without requesting nonexistent entries.

#### B: client state, nested requests, and a returned DataFrame

```python
class SwapiClient:
    def __init__(self, user_agent):
        self.headers = {"User-Agent": user_agent}
        self.num_requests = 0

    def __str__(self):
        return f"SwapiClient: {self.num_requests} requests made"

    def get_json(self, url):
        response = requests.get(url, headers=self.headers)
        self.num_requests += 1
        if response.status_code != 200:
            print(response.status_code, url)
            return None
        return response.json()

    def add_person(self, df, url):
        person = self.get_json(url)
        if person is None:
            return df
        first_film = self.get_json(person["films"][0])
        if first_film is None:
            return df
        row = {"name": person["name"],
               "gender": person["gender"],
               "birth_year": person["birth_year"],
               "num_films": len(person["films"]),
               "first_film": first_film["title"]}
        return pd.concat([df, pd.DataFrame([row])], ignore_index=True)
```

The quiz people have at least one film; an empty films list would need an explicit policy in a different problem. Use the first listed film URL, not the first character of a URL or a guessed movie title. The guards above leave the old table unchanged on failed requests. A failed response still increments the request counter.

Call `df_people = client.add_person(df_people, url)` to retain the returned table. Two valid people require four counted calls: person plus film for each. Unlike the lecture ChessComClient, this class has no cache; do not add one and accidentally change the expected count. `pd.DataFrame([row])` makes exactly one row.

#### C: filter first, then take distinct values

```python
bad_casual = trips.query(
    "rider_type == 'casual' and duration.str.isnumeric() == False"
)
print(pd.unique(bad_casual["duration"]))
```

Both conditions matter. Negative and decimal strings fail isnumeric because of their punctuation, even though other parsers may recognize numbers. This question requests the character-based string method. Use the generated DataFrame rather than hardcoding bad strings from one run.

#### D: replacement, numeric dtype, and summation

```python
inventory["count"] = inventory["count"].replace(corrupted, replacements)
inventory["count"] = pd.to_numeric(inventory["count"])
display(inventory)
print(inventory["count"].sum())
```

One replace call uses the two lists in matching order. Do not call replace separately in a loop or create a new table. Converting afterward allows numeric addition. The number of rows is not the number of units; count() is not sum(). Coercing all corruptions to missing would discard values the question tells you how to recover.

#### E: many-to-one merge and explicit column order

```python
df_votes = pd.read_csv("quiz_data/president_county_candidate.csv")
df_merged = pd.merge(df_votes, df_region, on="state", how="left")
df_merged = df_merged[["region", "state", "county", "candidate", "total_votes"]]
```

Region belongs to a state, so state is the shared key. Preserve the election rows. Unique state keys on the region side prevent row multiplication. Select the required output order explicitly. Check missing regions rather than assuming every name matched.

#### F: use the merge from E (the question's C reference is a typo)

```python
regional_means = (df_merged.query("candidate == 'Howie Hawkins'")
                  .groupby("region")["total_votes"].mean())
print(regional_means)
```

The result is a Series indexed by region. It is the average over retained county-candidate rows, not the total vote by region or the mean of state-level totals. Changing the grouping unit changes the question being answered.

#### G: implement both forms and check boundaries

```python
df_cars = pd.read_csv("quiz_data/features.csv")

def mileage_group(mpg):
    if pd.isna(mpg):
        return None
    if mpg <= 20:
        return "Low mileage"
    if mpg <= 34:
        return "Medium mileage"
    return "High mileage"

df_cars["mileage_apply"] = df_cars["mpg"].apply(mileage_group)
df_cars["mileage_cut"] = pd.cut(
    df_cars["mpg"], [-np.inf, 20, 34, np.inf],
    labels=["Low mileage", "Medium mileage", "High mileage"], right=True
)
```

20 is Low, 34 is Medium, and 34.1 is High. Supply three labels for four bin edges. The missing-value guard preserves missingness instead of classifying a missing measurement as High. The two result columns can hold matching labels despite different dtypes.

#### Quick self-checks and answers

1. **Why call `.json()`?** To obtain decoded data rather than the method object.
2. **Why request each resident URL?** The list stores links, not resident dictionaries.
3. **Why count a 404?** The request was still made, even though no usable record was returned.
4. **Why is B's count four for two people?** Two person requests plus two film requests, with no client cache.
5. **Why `[row]`?** A list of dictionaries tells Pandas that each dictionary is one observation.
6. **Why assign concat's result?** It returns a new table; discarding it loses the added row.
7. **Does isnumeric mean valid decimal number?** No; it checks numeric characters under the requested string rule.
8. **Can a left merge add rows?** Yes, if the right-side key has several matches.
9. **What is F's denominator?** The number of retained nonmissing county vote measurements per region.
10. **What does right=True mean?** Include each bin's upper endpoint, e.g. (20,34].
11. **Does one API page contain the whole season?** Not necessarily; follow the pagination rule until all results are covered.
12. **Does loading a cache refresh values?** No; it restores previously saved answers.

Practice questions are evidence of practiced skills, not a guarantee of actual exam coverage. These examples use the repository's saved-response setup for verification, not live service availability.
## Review priorities

- 18: decide the merge key and retained rows; inspect strings before replacing; distinguish numeric parsing from discarding data; trace interval boundaries.
- 19: state what each row represents before choosing mean/sum/count; filter the intended observations before grouping.
- 20: trace dictionary/list levels and distinguish embedded records from URL strings; choose load, loads, or response.json correctly.
- 21: check responses, preserve returned tables, count actual requests, separate cache hits from fresh fetches, and cover every page before claiming complete results.

Original code cells, outputs, and metadata are preserved. The examples are checked using local saved data and response stand-ins; no claim is made about live API availability or a full execution of every original cell, some of which are incomplete exercises or deliberate error demonstrations.


---

<a id="related-lab8"></a>

## 8. Lab 8: method chaining and super

Source: [Lab_08.ipynb](Lab_08/Lab_08.ipynb)

### Study summary: Lab 8 — method chaining, super(), and a model builder

**Purpose:** understand what every step returns, then reuse a parent's initialization and methods without copying them.

##### Chaining depends on returned objects

```python
top5 = (df_results.query("raceId >= 500")
        .groupby("constructorId")["points"]
        .mean().sort_values(ascending=False).iloc[:5])
```

After query the result is a DataFrame; after groupby and selecting points it is a SeriesGroupBy; mean, sorting, and iloc produce Series here. A chain need not return the same type at every step. The next operation must be valid for the previous return value.

Original `model.fit(...)` stores coefficients but returns None. Thus `model.fit(...).predict(...)` attempts to call predict on None and fails. Add `return self` to fit if you want the fitted model back for chaining. This does not create a copy.

##### super() and inheritance

`super().__init__([f_0, f_1])` initializes this same subclass instance with the parent's logic. It does not build a separate parent object. You do not supply self manually. Once you define a child initializer, parent initialization is not automatic.

The ModelBuilder parent initializes a per-instance features list and hyperparameters dictionary. Its add_feature, set_hyperparameter, and show methods return self. The subclass adds a learned rule and training accuracy.

##### All four DecisionTreeBuilder methods

The following methods belong inside `DecisionTreeBuilder(ModelBuilder)` alongside the supplied train method.

```python
def __init__(self):
    super().__init__()
    self.set_hyperparameter("min_samples", 1)
    self.rule = None
    self.train_accuracy = None

def add_feature(self, feature):
    if feature in self.features:
        print(f"'{feature}' already added, skipping")
    else:
        super().add_feature(feature)
    return self

def predict(self, row):
    assert self.rule is not None, "train a valid rule first"
    col, threshold = self.rule
    return 1 if row[col] > threshold else 0

def show(self):
    super().show()
    if self.rule is None:
        print("Not trained yet (or no valid split found)")
    else:
        col, threshold = self.rule
        print(f"Learned rule: predict 1 if {self.features[col]} > {threshold}")
        print(f"Training accuracy: {self.train_accuracy}")
    return self
```

The constructor must return None implicitly; it is not a chainable configuration method. Add_feature must return self both for a new feature and for a skipped duplicate. Predict deliberately ends a chain by returning the requested classification, rather than self.

##### Understand the supplied training loop

This model is one yes/no split, often called a decision stump. A feature is an input measurement, such as hours studied. A hyperparameter is a user-chosen setting, such as min_samples. A learned threshold is selected from the data during training.

Train loops through feature indices, then sorted distinct observed thresholds. `set(...)` removes duplicates. `sum(row[col] > threshold for row in rows)` counts how many examples lie above a threshold. Reject a split with fewer than min_samples on either side using continue. Create predicted labels and use zip plus a Boolean sum to calculate the proportion correct. Retain the candidate only if its accuracy is greater than the previous best, so the first candidate wins a tie. Store `(col, threshold)` as a tuple and return self.

##### All test results and check-your-understanding answers

| Test | Chosen rule | Training accuracy | Prediction for `[4,4]` |
|---|---|---|---|
| 1 | hours_studied > 3 | 1.0 | 1 / pass |
| 2 | hours_slept > 5 | 1.0 | 0 / fail |
| 3, min_samples=3 | hours_slept > 7 | 5/6 | 0 / fail |

The perfect rule from Test 2 leaves only two examples on one side, so Test 3 forbids it. Equality with the threshold predicts 0 because the test is strictly greater than.

If add_feature returns None when adding a new feature, the second call in the first feature chain fails with a NoneType AttributeError. If the child omits `super().__init__()`, setting the default hyperparameter encounters a missing hyperparameters attribute. A number is the right return value for predict because prediction is its requested result.

**Quiz extensions:** explain why a missing return on only one branch causes input-dependent chain failures. Distinguish training accuracy from performance on new data. If no candidate split is valid, rule remains None; guard prediction instead of unpacking a nonexistent tuple. The supplied train loop assumes nonempty, matching rows and labels and valid feature positions.

---

<a id="related-lab9"></a>

## 9. Lab 9: trigram language model

Source: [Lab_09.ipynb](Lab_09/Lab_09.ipynb)

### Study summary: Lab 9 — tokens, trigrams, counts, and conditional probabilities

This lab applies Lectures 18–20's ideas to text: clean representations, transform Series, change what a row means, count categories, and interpret labels versus values. It does not request an API; Lecture 21 explains another possible way to obtain a dataset before this analysis.

#### 1. Tokenization: text becomes a list of words

```python
hotels["tokens"] = hotels["review"].str.findall("[A-Za-z']+")

def lower_list(words):
    result = []
    for word in words:
        result.append(word.lower())
    return result

hotels["tokens"] = hotels["tokens"].apply(lower_list)
```

The regular-expression pattern matches runs of ASCII letters and straight apostrophes. This allows a contraction such as don't to remain one token while excluding digits and most punctuation. Each review started as a string; each tokens cell is now a list. `lower_list` takes one list, not one word; apply passes each list cell to that function. Lowercasing makes Room and room count together.

This pattern is deliberately limited: accented letters, curly apostrophes, and languages outside A–Z are not handled completely. It also removes sentence punctuation, so the later windows can span sentence boundaries. These choices affect what counts as the same word. A missing review is not a list; for a dataset with missing reviews, drop or explicitly handle those records before calling lower_list.

#### 2. Sliding windows: a list becomes a list of tuples

```python
def get_trigrams(words):
    trigrams = []
    for i in range(len(words) - 2):
        trigrams.append((words[i], words[i+1], words[i+2]))
    return trigrams

hotels["trigrams"] = hotels["tokens"].apply(get_trigrams)
```

A trigram is three adjacent tokens in their original order. A review of N words produces max(N-2,0) trigrams. Stop at N-3 so i+2 stays inside the list. Fewer than three words naturally produce an empty list because the range is empty. Tuples are immutable and hashable when their elements are strings, so these tuples can serve as counted labels. A list is not an interchangeable index key.

For `this was a very bad hotel`, the windows are `(this,was,a)`, `(was,a,very)`, `(a,very,bad)`, `(very,bad,hotel)`. Construct windows per review, then combine them; do not accidentally join the last two words of one review to the first word of the next.

#### 3. Change the row unit, then count

```python
all_trigrams = hotels["trigrams"].explode().dropna()
tri_counts = all_trigrams.value_counts()
tri_probs = all_trigrams.value_counts(normalize=True)
top_15 = tri_probs.head(15)
top_15.plot(kind="bar", figsize=(12,4))
plt.title("Most frequent hotel-review trigrams")
plt.ylabel("Probability")
plt.xticks(rotation=45)
plt.show()
```

Explode gives each trigram occurrence its own row and repeats the originating review label. An empty list becomes a missing row, so dropna removes it before counting. The unit changed from **one review** to **one trigram occurrence**; length now measures occurrences rather than reviews.

Value_counts returns a Series whose index is distinct trigrams and whose values are their counts, sorted highest first. With normalize=True, each count is divided by the total number of observed trigrams. The resulting probabilities sum to approximately one for a nonempty corpus. The displayed top 15 alone usually do not sum to one: the other observed trigrams still carry probability mass.

#### 4. Condition on a two-word prefix and predict the third

```python
def next_word_distribution(tri_probs, prefix):
    mask = tri_probs.index.map(lambda trigram: trigram[:2] == prefix)
    candidates = tri_probs[mask]
    if candidates.empty:
        return candidates
    return candidates / candidates.sum()

candidate_trigrams = next_word_distribution(tri_probs, ("the", "room"))
if not candidate_trigrams.empty:
    print(candidate_trigrams.head(10))
    most_likely_trigram = candidate_trigrams.index[0]
    print(most_likely_trigram[2], candidate_trigrams.iloc[0])
```

The first two tuple entries identify the prefix; entry 2 is the predicted next word. Use index.map because the trigrams are the index of tri_probs. Applying check_for_prefix to tri_probs itself would pass probability floats to a function expecting tuples. A mask built from all_trigrams is also inappropriate: it describes occurrence rows, not the distinct-label rows of tri_probs.

Before renormalization, selected values are overall trigram probabilities P(the,room,w), and their sum is the mass of the prefix event. Dividing by that sum yields conditional probabilities P(w | the,room). Ratios are preserved while the selected distribution sums to one. Equivalently, divide each matching trigram's count by the total count of all trigrams with that prefix. Repeat with `(front,desk)` to answer the last exercise.

The inherited order remains descending because every selected probability is divided by the same positive number. `.index[0][2]` retrieves the word; `.iloc[0]` retrieves its probability. Avoid positional guessing with bare Series integer indexing.

#### Useful extensions and limits

- No matching prefix produces an empty distribution. Do not divide by zero or index its nonexistent first entry.
- These are empirical frequencies in this hotel corpus, not universal probabilities about English. Repeated wording and long reviews influence occurrence counts.
- Restricting the corpus to high-rated reviews can change the distribution; that answers a conditional-on-rating question and uses a different population.
- A training example seen many times can be memorized. Predictive evaluation should use reviews excluded from counting, rather than treating training fit as independent accuracy.
- An unseen trigram has no observed count, not proof of impossibility. Smoothing or backing off to a shorter prefix are possible model extensions; the lab does not implement them.
- Renormalizing the top ten displayed candidates changes the event to “among the top ten.” Normalize all prefix matches first if you want the original next-word distribution.

**Concept links:** text lowercasing is standardization (18b); transforming each list with apply is recoding (18c); value_counts is category aggregation (19); navigating nested lists/tuples and knowing the current object type uses the same reasoning as nested JSON (20). Each chain works only because the previous operation returns a suitable next object (Lab 8).

---

<a id="related-assignment8"></a>

## 10. Assignment 8: cleaning, merging, recoding, aggregation

Source: [Assignment8.ipynb](_assignments/assignment_08/Assignment8.ipynb)

### Study summary: Assignment 8 — the complete cleaning-to-aggregation workflow

This notebook applies Lectures 18–19 directly. These notes explain the tasks and reusable patterns; they preserve all original answer cells.

#### (a) Inspect and clean recorded numbers

First use `df.query("reported_value.str.isnumeric() == False")` and pd.unique on that subset's reported_value column to inspect distinct problematic strings. The actual method spelling is **isnumeric()**, not the assignment text's `.str.is_numeric`.

The provided strings include commas, approximate markers, parentheses, written-out numbers, and units. Replacements must encode the intended meaning: removing a comma from 1,250 preserves 1250, but dropping letters from eighteen would destroy its value. A parenthesized number can mean different things in different datasets, so confirm the task's convention before choosing its numeric replacement. Units and approximate values also require interpretation, not blind deletion.

```python
# Pattern: mapping contains the deliberately chosen corrections.
df["reported_value"] = df["reported_value"].replace(mapping)
df["reported_value"] = pd.to_numeric(df["reported_value"])
print(df["reported_value"].mean())
```

Checking string characters is a diagnostic, replacement corrects known representations, and to_numeric establishes a numeric dtype. They have different jobs. Coercing every unrecognized string to missing does not recover its known meaning and changes which observations enter the mean.

#### (b) Standardize categories

```python
df_movies["country"] = df_movies["country"].replace(
    {"American": "USA", "Korean": "ROK"}
)
```

Replace only the intended values and leave other countries as recorded. This is value replacement, not a rename of the column label. Keep the returned Series by assigning it back.

#### (c) Attach the requested score column

```python
df_movie_scores = pd.merge(
    df_movies, df_scores[["title", "imdb_score"]], on="title", how="left"
)
```

The secondary subset needs title for matching plus imdb_score for the new information. Leaving out director is part of the requirement. A left merge preserves the movie observations. In this supplied small table title is the intended key; in a broader film database, remakes can share titles and a stronger identifier would be needed.

#### (d) Wage categories

```python
players["wage_level"] = pd.cut(
    players["wage_eur"], [-np.inf,50000,100000,200000,np.inf],
    labels=["Low","Medium","High","Elite"], right=True
)
```

Read players from data/players_15.csv first. Exactly 50,000 is Low, 100,000 Medium, and 200,000 High. These are adjacent right-closed intervals. Missing wages stay missing. This creates categorical labels and retains the original numeric wages.

#### (e) A ratio, then an average by wage group

```python
players["cost_per_rating"] = players["wage_eur"] / players["overall"]
grouped_players = players.groupby("wage_level", observed=True)
mean_cost = grouped_players["cost_per_rating"].mean().sort_values(ascending=False)
```

Use the player table from (d), not the movie table from (b); the cross-reference in the original instructions is inconsistent. Observed=True explicitly reports observed categorical groups; if an exercise requires empty categories too, use the appropriate policy deliberately. Check a denominator can be used before computing a ratio in a general dataset.

The **mean of individual ratios** is not generally the ratio of totals or ratio of means. This task asks for the first: compute a cost for each player, then average those costs within the wage group. Ranking descending places the highest average expenditure per rating point first; this is not automatically a measure of player quality.

#### (f) Named summaries by sales category

```python
category_summary = (sales.groupby("Category")
    .agg(total_units=("Units Sold","sum"), mean_revenue=("Revenue ($)","mean"))
    .round(2))
```

Read sales from data/monthlysalesdata.csv. Each keyword names an output column; its tuple selects an input column and operation. Sum units, average revenue per sale-record, and round the final table. Rounding values does not guarantee every display renderer prints trailing zeroes; numeric values and presentation are separate.

#### (g) Custom aggregation by branch

```python
def count_high_ratings(ratings):
    return (ratings >= 4.5).sum()

branch_summary = (sales.groupby("Branch")
    .agg(branch_revenue=("Revenue ($)","sum"),
         mean_rating=("Customer Feedback (1-5)","mean"),
         num_hi_ratings=("Customer Feedback (1-5)",count_high_ratings)))
```

The custom function receives one group's entire Series and returns one scalar. The comparison produces Booleans and their sum counts qualifying observations. Pass the function itself, not count_high_ratings() and not an invented string name. The threshold is inclusive: 4.5 qualifies.

**Useful extensions:** inspect which missing measurements are excluded from means; distinguish size from count when counting rows; check merge-key uniqueness; and state what a row represents before calling a statistic an average. The same operations recur in Quiz 5 C–G with different subjects.

---

<a id="related-assignment9"></a>

## 11. Assignment 9(a–c): JSON and cached API client

Source: [Assignment9.ipynb](_assignments/assignment_09/Assignment9.ipynb)

### Study summary: Assignment 9(a–c) — connected JSON, flattening, and a cached client

Only parts a–c directly support Lectures 20–21. Parts d–f introduce Lecture 22 vectorization and timing; they are outside this guide's 18–21 scope. These notes preserve your saved answer code and do not claim a fresh review of the whole assignment.

#### (a) Request, inspect, and follow another record

Start from a Pokémon URL. requests.get returns a response, status_code describes it, and response.json() gives a dictionary. Follow the nesting one step at a time:

```python
first_ability = pikachu["abilities"][0]["ability"]
first_ability_name = first_ability["name"]
first_ability_url = first_ability["url"]
```

Abilities is a list; element zero is a dictionary; its ability value is another dictionary. That inner name is text and the URL is text pointing to a **different** record. Requesting first_ability_url obtains the ability's dictionary. It contains a pokemon list; each entry's `["pokemon"]["name"]` gives an associated Pokémon's name.

A nested URL is not automatically fetched by JSON decoding. The consumer decides which links to follow. Preserve input list order if the task requires it. Check status before assuming a success schema; a response can be JSON describing an error instead of the expected object.

Saving the dictionary with `with open(..., "w", encoding="utf-8")` and json.dump(..., indent=4) helps visual inspection but overwrites an existing output file of that name. The loaded variable is already usable; saving is not needed to make it a dictionary.

#### (b) Convert one record into a fixed row schema

The output row has scalar columns for id, name, height, weight, type_1, type_2, three abilities, and six stats. Optional values should be None instead of breaking the schema. This makes one-row DataFrames line up across records that have different numbers of types or abilities.

Initialize optional ability columns to None, then inspect each original position. Hidden abilities remain None **in their original slot**; do not compact later visible abilities into earlier slots. The supplied Pikachu example therefore has static as ability_1 and None as ability_2 because its second listed ability is hidden.

```python
for i, entry in enumerate(pokemon["abilities"][:3], start=1):
    if not entry["is_hidden"]:
        row[f"ability_{i}"] = entry["ability"]["name"]

for entry in pokemon["stats"]:
    column = entry["stat"]["name"].replace("-", "_")
    row[column] = entry["base_stat"]
```

Enumerate supplies a position and value together. Starting at one matches the requested column names. The first replacement above is string replacement on one label, not Series.replace on a column. It standardizes special-attack to special_attack. Each stat entry contains both its meaning and its value; use the explicit name rather than assuming an unexplained list order.

Type_2 needs a length check before reading types[1]. None means the optional field is absent or excluded by the hidden-ability rule, not that its numeric measurement equals zero. JSON itself cannot serialize every Python object type, so preserve ordinary compatible scalar/list/dictionary forms when saving.

#### (c) The client owns fetching state, not the row schema

PokeClient stores headers, sleep duration, a URL→decoded-data cache, and num_requests. Its get_json accepts a path, builds the full URL, returns a cached value when permitted, otherwise requests/counts/pauses/checks/caches/returns. Failed HTTP responses count as attempted fetches but are not stored as successful Pokémon. A cache hit returns before another request and counter increment.

The class's add_pokemon delegates fetching to self.get_json, then delegates schema conversion to pokemon_to_row. It wraps the row dictionary in a list, concatenates it with the table, and **returns** the combined table. The caller keeps it with `df_static = client.add_pokemon(df_static, name)`.

```python
def add_pokemon(self, df, name):
    pokemon = self.get_json(f"/pokemon/{name}")
    if pokemon is None:
        return df
    row = pokemon_to_row(pokemon)
    return pd.concat([df,pd.DataFrame([row])], ignore_index=True)
```

This method belongs inside PokeClient, with pokemon_to_row already defined. Its failure policy preserves the existing table; it does not append a bogus empty record. Because concat returns a table, ignoring that return loses the added row. A function that returns the unchanged df on failure keeps the caller's expected return type consistent.

**Connection to Quiz 5:** SwapiClient uses the same pattern, but follows a first-film URL as well and has no cache. Two valid people therefore need four counted requests. Copying caching into that quiz class changes its required behavior even though caching is useful in the lecture client.

**Extensions:** a URL cache can become stale; a normalized path avoids treating harmless spelling differences as separate keys; missing optional schema fields differ from a failed request; and passing minimal assertion tests does not prove all input shapes are handled. No fresh network access is required to study the repository's saved Pokémon dictionaries.