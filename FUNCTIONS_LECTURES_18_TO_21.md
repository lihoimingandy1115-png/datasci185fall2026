# Function-by-function guide: Lectures 18–21 and related practice

This reference explains the functions and constructs in the original Lecture 18a–c, 19, 20, and 21 code, Labs 8–9, Assignment 8, Assignment 9(a–c), and Practice Quiz 5, including required operations described in instructions but not yet implemented in starter cells. The operation inventory below was checked against function calls and named definitions in original executable cells. Marked extensions explain directly useful neighboring operations. Assignment 9(d–f), Lecture 22, and Assignment 10 concern later vectorization and are outside this requested lecture range.

## How to read a call before using it

In `table.sort_values("score", ascending=False)`, table is the object we work ON; sort_values is its method; "score" is a positional argument identifying the sorting column; ascending=False is a keyword argument setting direction. The method returns a sorted table. A statement such as `sorted_table = ...` retains that return. Not every method modifies its receiver, and not every method returns a useful object.

Parameters are the input names in a function definition; arguments are the actual values supplied in a call. A default, such as use_cache=True, is used when the caller does not supply that parameter. A receiving object before a dot is also an input even when it does not appear inside parentheses. For an instance method, Python supplies self automatically.

A function name without parentheses denotes the callable object. A call with parentheses asks it to run now. `series.apply(convert)` passes the function for apply to call on every entry. `response.json()` calls a method now because we need its returned dictionary. These are different intentional choices, not inconsistent punctuation.

Each entry below has SIX parts: meaning, input arguments, returned value/effect, a small usage, course applications, and a specific trap. Example variable names such as df, values, groups, or person refer to the inputs described in that entry; snippets are independent examples rather than one large program to execute in order. Imports are pandas as pd, numpy as np, matplotlib.pyplot as plt, plus json/time/requests/random or numpy.linalg as la where relevant.

The beginner chapters introduce concepts with tables: [beginner walkthrough](BEGINNER_LECTURES_18_TO_21.md). The longer derivations and lecture traces are in [detailed tutorial](DETAILED_LECTURES_18_TO_21.md). Worked quiz/assignment/lab chapters are in [complete guide](STUDY_GUIDE_LECTURES_18_TO_21.md).

## Contents

- [Course coverage](#course-coverage)
- [Complete function reference](#complete-functions)
- [Worked applications: which arguments solve which task](#worked-applications)

<a id="course-coverage"></a>

## Course coverage

| Material | Source | Distinct call names checked | Named classes/functions checked |
|---|---|---:|---:|
| Lecture 18a | [lecture_18a_merging.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18a_merging.ipynb) | 8 | 0 |
| Lecture 18b | [lecture_18b_cleaning.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18b_cleaning.ipynb) | 14 | 0 |
| Lecture 18c | [lecture_18c_recoding.ipynb](lecture_18_Merging_Cleaning_Recoding/lecture_18c_recoding.ipynb) | 9 | 1 |
| Lecture 19 | [Lecture19.ipynb](Lecture_19_grouping_aggregating/Lecture19.ipynb) | 26 | 2 |
| Lecture 20 | [Lecture20_JSON.ipynb](Lecture_20_JSON/Lecture20_JSON.ipynb) | 29 | 1 |
| Lecture 21 | [Lecture21_APIs.ipynb](Lecture_21_APIs/Lecture21_APIs.ipynb) | 57 | 20 |
| Lab 8 | [Lab_08.ipynb](Lab_08/Lab_08.ipynb) | 34 | 12 |
| Lab 9 | [Lab_09.ipynb](Lab_09/Lab_09.ipynb) | 14 | 3 |
| Assignment 8 | [Assignment8.ipynb](_assignments/assignment_08/Assignment8.ipynb) | 1 | 0 |
| Assignment 9(a–c) | [Assignment9.ipynb](_assignments/assignment_09/Assignment9.ipynb) | 21 | 7 |
| Practice Quiz 5 | [practice_quiz_5.ipynb](_quizzes/practice_quiz_5/practice_quiz_5.ipynb) | 14 | 6 |

The counts describe source vocabulary, not a promise that every original exercise cell runs successfully. Incomplete cells, IPython magic setup lines, and deliberate error demonstrations must be understood in context. Operations requested only in prose were added explicitly for the assignments, quizzes, and lab tasks.


<a id="complete-functions"></a>

## Complete function reference

- [pd.DataFrame(data, columns=..., index=...)](#function-dataframe)
- [pd.Series(data, index=..., name=...)](#function-series)
- [pd.read_csv(filepath, usecols=..., dtype=..., nrows=...)](#function-readcsv)
- [df.head(n=5) and df.tail(n=5)](#function-headtail)
- [df.query(expr)](#function-query)
- [df.loc[rows, columns] and df.iloc[rows, columns]](#function-indexing)
- [series.item()](#function-item)
- [pd.merge(left, right, on=..., how=..., suffixes=...)](#function-merge)
- [merge checking: validate=..., indicator=...](#function-mergechecks)
- [df.rename(columns=mapping, inplace=False)](#function-rename)
- [df.drop(columns=..., index=..., inplace=False)](#function-drop)
- [series.str.isnumeric()](#function-isnumeric)
- [series.replace(to_replace, value=...)](#function-replace)
- [string.replace(old, new) and series.str.replace(pat, repl, regex=False)](#function-strreplace)
- [pd.to_numeric(arg, errors="raise")](#function-tonumeric)
- [pd.unique(values), series.unique(), series.nunique(dropna=True)](#function-unique)
- [pd.isna(value), series.isna(), series.notna()](#function-missing)
- [series.dropna() and df.dropna(subset=..., how=...)](#function-dropna)
- [Series.apply(func, args=(), **kwargs)](#function-apply)
- [Index.map(func) and Series.map(mapping_or_func)](#function-map)
- [pd.cut(x, bins, labels=..., right=True, include_lowest=False)](#function-cut)
- [df.groupby(by, as_index=True, dropna=..., observed=..., sort=...)](#function-groupby)
- [Series/DataFrame/GroupBy.agg(...)](#function-agg)
- [Series/GroupBy.mean() and np.mean(values)](#function-mean)
- [Series/GroupBy.sum(), np.sum(values), and built-in sum(iterable)](#function-sum)
- [GroupBy.size() and Series/GroupBy.count()](#function-countsize)
- [Series/GroupBy.min(), max(); built-in min(...) and max(...)](#function-minmax)
- [series.std(ddof=1) and np.std(values, ddof=0)](#function-std)
- [series.sort_values(ascending=...) and df.sort_values(by=..., ascending=...)](#function-sortvalues)
- [series/df.round(decimals=...) and round(number, ndigits=...)](#function-round)
- [series.value_counts(normalize=False, sort=True, ascending=False, dropna=True)](#function-valuecounts)
- [series.all() and all(iterable)](#function-all)
- [series.isin(values)](#function-isin)
- [series.astype(dtype)](#function-astype)
- [pd.concat(objs, axis=0, ignore_index=False, join="outer")](#function-concat)
- [df.drop_duplicates(subset=..., keep="first")](#function-duplicates)
- [df.reset_index(drop=False, inplace=False)](#function-resetindex)
- [df.copy() and list.copy()](#function-copy)
- [df.to_csv(path, index=True)](#function-tocsv)
- [json.loads(s)](#function-loads)
- [json.dumps(obj, indent=...)](#function-dumps)
- [json.load(fp)](#function-load)
- [json.dump(obj, fp, indent=...)](#function-dump)
- [open(file, mode="r", encoding=...) with a with block](#function-open)
- [file.read(size=...) and file.closed](#function-read)
- [dictionary.get(key, default=None)](#function-dictget)
- [dictionary.keys(), dictionary.values(), dictionary.items()](#function-keys)
- [list.append(item) and list.extend(iterable)](#function-appendextend)
- [string.lower() and string.strip()](#function-lowerstrip)
- [pd.to_datetime(arg, unit=..., utc=...)](#function-datetime)
- [Timestamp date components and pd.Timestamp.today()](#function-timestamp)
- [requests.get(url, headers=..., params=..., timeout=...)](#function-request)
- [response.status_code and response.json()](#function-response)
- [time.sleep(secs)](#function-sleep)
- [time.time()](#function-time)
- [random.seed(a) and random.sample(population, k)](#function-sample)
- [print(*objects, sep=" ", end="\n") and display(*objects)](#function-printdisplay)
- [type(obj), isinstance(obj, classinfo), and help(obj)](#function-typehelp)
- [len(obj), list(iterable), set(iterable), sorted(iterable)](#function-length)
- [range(start, stop, step), zip(...), enumerate(iterable, start=0)](#function-rangezipenum)
- [int(value), float(value), str(value), abs(value)](#function-scalarcasts)
- [series.str.findall(pat, flags=0)](#function-findall)
- [series.explode(ignore_index=False)](#function-explode)
- [np.array(object, dtype=...)](#function-array)
- [np.zeros(shape, dtype=...)](#function-zeros)
- [np.linspace(start, stop, num=50)](#function-linspace)
- [np.sin(x), np.cos(x), np.sqrt(x)](#function-trigmath)
- [numpy.linalg.solve(a, b), array.T, and @](#function-solve)
- [plt.barh(y, width, ...)](#function-barh)
- [series.plot(kind=..., figsize=..., ...)](#function-seriesplot)
- [plt.xlabel(text), plt.ylabel(text), plt.title(text)](#function-plotlabels)
- [plt.xlim(left, right) and plt.xticks(rotation=...)](#function-plotlimits)
- [plt.show()](#function-show)
- [Common attributes and operators: shape, columns, index, values, dtype, status_code](#function-attrs)
- [def, return, lambda, for, if, continue, break, try/except, assert, *, **kwargs](#function-syntax)
- [check_hemisphere(lat), mileage_group(mpg), group_party(party), get_region(state)](#function-hemisphere)
- [count_unique(col) and count_high_ratings(ratings)](#function-customagg)
- [stats_to_rows(username, stats)](#function-statsrows)
- [game_to_row(game)](#function-gamerow)
- [group_result(result)](#function-groupresult)
- [standalone get_json(url)](#function-fetchfunc)
- [ChessComClient(user_agent, sleep_seconds=0.5)](#function-chessconstructor)
- [ChessComClient.get_json(path, use_cache=True)](#function-chessget)
- [client.get_profile(username, use_cache=True) and get_stats(username, use_cache=True)](#function-profiles)
- [client.save_cache(path) and client.load_cache(path)](#function-cachepersist)
- [client.get_num_requests(), __str__(self)](#function-clientcountstr)
- [MyChessComClient(...), get_games(username, year, month, use_cache=True)](#function-gamesclient)
- [RatingsTracker(client, csv_path)](#function-trackerinit)
- [tracker.get_ratings() and tracker.get_usernames()](#function-trackerget)
- [tracker.add_player(username)](#function-addplayer)
- [tracker.refresh()](#function-refresh)
- [StreamingClient(...), get_streaming_platforms(username)](#function-streaming)
- [get_season_results(season)](#function-season)
- [get_resident_names(url)](#function-residents)
- [SwapiClient(user_agent), get_json(url)](#function-swapiinit)
- [SwapiClient.add_person(df, url)](#function-addperson)
- [pokemon_to_row(pokemon)](#function-pokerow)
- [PokeClient(user_agent, sleep_seconds=0.2), get_json(path, use_cache=True), add_pokemon(df,name)](#function-pokeclient)
- [Quiz setup: question_c(), question_d(), question_e(), CachedResponse, get_from_cache(url, headers=None, **kwargs)](#function-setup)
- [lower_list(words)](#function-lowerlist)
- [get_trigrams(words)](#function-trigrams)
- [check_for_prefix(trigram)](#function-prefix)
- [super() and super().__init__(...)](#function-super)
- [OrdinaryLeastSquares(function_list), fit(x,y), predict(x)](#function-ols)
- [SimpleLinearRegression(), compute_r_squared()](#function-slr)
- [ModelBuilder(), add_feature(feature), set_hyperparameter(name,value), show()](#function-builder)
- [DecisionTreeBuilder(), train(rows,labels), predict(row), show()](#function-tree)

<a id="function-dataframe"></a>

### 1. pd.DataFrame(data, columns=..., index=...)

**What it is:** Builds a labeled table. Each column describes one kind of information, and each row is an observation. A constructor is a call that creates a new object.

**What we pass in:** data can be a dictionary of equally long column lists, a list of row dictionaries, or rectangular row data. columns optionally names/selects the columns; index optionally supplies row labels. A list around one row dictionary explicitly means one observation.

**What comes back or changes:** A new DataFrame. A nested input can produce list/dictionary-valued cells instead of the flat measurements you intended.

```python
row = {"name":"Ana", "score":80}
df = pd.DataFrame([row])
```

**Where you use it:** Lecture 20 flattening; Quiz 5 B; Assignment 9(b–c); small lecture examples.

**Mistake to avoid:** pd.DataFrame(row) with only scalar values does not express one row the way pd.DataFrame([row]) does.


<a id="function-series"></a>

### 2. pd.Series(data, index=..., name=...)

**What it is:** Builds one labeled sequence, like one table column. Labels are its index; the numeric/string entries are its values.

**What we pass in:** data is a list, array, or mapping. index supplies one label per entry when needed. name supplies an optional description of the Series.

**What comes back or changes:** A Series, not a two-dimensional DataFrame.

```python
scores = pd.Series([80,90], index=["Ana","Ben"], name="score")
```

**Where you use it:** Useful for understanding Lecture 19 output and making small tests.

**Mistake to avoid:** The displayed index is not a second measurement column.


<a id="function-readcsv"></a>

### 3. pd.read_csv(filepath, usecols=..., dtype=..., nrows=...)

**What it is:** Reads a CSV file, a text file organized into records and separated fields, into a DataFrame.

**What we pass in:** filepath is the source path string. usecols optionally selects column names; dtype can specify storage types, such as {"time_control":str}; nrows optionally reads only the first number of records. The ordinary course call uses only the path.

**What comes back or changes:** A new DataFrame. Without explicit type choices, Pandas infers types from the recorded values.

```python
df = pd.read_csv("data/features.csv")
```

**Where you use it:** All four lectures, Assignment 8, Quiz 5 E/G, and Labs 8–9.

**Mistake to avoid:** Relative paths are interpreted from the working directory. Reading numeric-looking text can change the inferred dtype.


<a id="function-headtail"></a>

### 4. df.head(n=5) and df.tail(n=5)

**What it is:** Show a small portion of a table or Series so you can inspect it without printing everything.

**What we pass in:** n is an integer number of rows. Head takes the first n; tail takes the last n. The receiver, df, is also an input even though it appears before the dot.

**What comes back or changes:** A selected DataFrame or Series of the same general type; the original is not shortened.

```python
first_two = df.head(2)
last_two = df.tail(2)
```

**Where you use it:** Lecture 18 inspections, Lecture 21 new rows, Lab 9 top trigrams.

**Mistake to avoid:** Head does not mean largest: sort the measurement first if you want the highest values.


<a id="function-query"></a>

### 5. df.query(expr)

**What it is:** Selects rows by evaluating a Boolean condition written as text. A Boolean is True or False.

**What we pass in:** expr is a string. Bare names refer to columns; @name refers to a Python variable. Quotes mark string VALUES, and backticks surround unusual column LABELS. and/or combine conditions within the query expression.

**What comes back or changes:** A filtered DataFrame. Rows that do not satisfy the expression are absent from the result.

```python
threshold = 20
part = df.query("mpg > @threshold and cylinders == 4")
```

**Where you use it:** Quiz 5 C/F and lecture filtering before aggregation.

**Mistake to avoid:** A Python variable is not automatically a column; writing threshold without @ asks for that name inside the query environment.


<a id="function-indexing"></a>

### 6. df.loc[rows, columns] and df.iloc[rows, columns]

**What it is:** Select data by LABEL with loc or by zero-based POSITION with iloc. These are indexing interfaces, not ordinary function calls.

**What we pass in:** Supply labels or label lists/slices to loc. Supply integer positions, lists, or slices to iloc. A colon alone means all positions on that axis. Iloc slices exclude the stop; valid loc label slices normally include their endpoint.

**What comes back or changes:** A scalar, Series, or DataFrame depending on whether you select a single value, one dimension, or a block.

```python
value = df.loc[0,"mpg"]
block = df.iloc[0:3,0:2]
```

**Where you use it:** Top-five results in Lectures 19/21; Lab 9 most likely probability; foundational Pandas selection.

**Mistake to avoid:** Sorting usually keeps old index labels. Iloc[0] is the first sorted row; loc[0] asks for label zero.


<a id="function-item"></a>

### 7. series.item()

**What it is:** Extracts the only value from a one-element Series, so a table lookup becomes an ordinary scalar.

**What we pass in:** No explicit arguments. The receiving Series must have exactly one element.

**What comes back or changes:** That single scalar. It raises an error if the Series has zero or multiple entries.

```python
year = race_info["year"].item()
```

**Where you use it:** Lecture 18a manually follows race and circuit IDs before introducing merge.

**Mistake to avoid:** Item is not a general “take the first row” command. Several matches suggest the key is not unique.


<a id="function-merge"></a>

### 8. pd.merge(left, right, on=..., how=..., suffixes=...)

**What it is:** Attaches information by matching identifiers. A key is the column or column combination identifying related observations.

**What we pass in:** left and right are the first/second DataFrames. on names shared matching column(s). how determines unmatched records: left keeps left observations, right keeps right observations, inner keeps matches, outer includes both. suffixes is a left/right pair for overlapping non-key column names. Different key labels use left_on/right_on instead of on.

**What comes back or changes:** A new combined DataFrame. A left row with several right matches is repeated; left does not guarantee an unchanged row count.

```python
merged = pd.merge(votes, regions, on="state", how="left")
```

**Where you use it:** Lecture 18a; Assignment 8(c); Quiz 5 E; group-summary merge-back and old/new ratings.

**Mistake to avoid:** On chooses how to match, while how chooses which observations survive. Neither means match by displayed row number.


<a id="function-mergechecks"></a>

### 9. merge checking: validate=..., indicator=...

**What it is:** Makes assumptions about a join visible instead of accepting accidental many-to-many combinations.

**What we pass in:** validate="many_to_one" checks unique right-side keys; "one_to_one" checks uniqueness on both sides. indicator=True adds a column describing left_only/right_only/both matches. These are optional merge arguments, not separate functions.

**What comes back or changes:** The merge result, or a validation error when the declared relationship is violated.

```python
checked = pd.merge(votes, regions, on="state", how="left", validate="many_to_one")
```

**Where you use it:** Useful extension to Lecture 18 and Quiz 5 E.

**Mistake to avoid:** A test should express the intended relationship, not be removed just because it exposes duplicate keys.


<a id="function-rename"></a>

### 10. df.rename(columns=mapping, inplace=False)

**What it is:** Changes column labels without changing the values inside those columns.

**What we pass in:** columns is a dictionary mapping old label to new label. With inplace=False, keep the returned table; with inplace=True, the receiver changes and the call returns None.

**What comes back or changes:** A renamed table by default, or None for an in-place call.

```python
df = df.rename(columns={"votes":"total_votes"})
```

**Where you use it:** Lecture 18b consistent headers; Lecture 20 driverId to driverRef.

**Mistake to avoid:** The old label must match exactly. Spaces and underscores are different characters.


<a id="function-drop"></a>

### 11. df.drop(columns=..., index=..., inplace=False)

**What it is:** Removes selected labeled columns or rows. It is not a missing-value detector.

**What we pass in:** columns names the columns to remove, as one label or a list. index names ROW LABELS to remove. Inplace=False returns a new table; True changes the receiver and returns None.

**What comes back or changes:** A table without the specified labels, or None for in-place use.

```python
without_group = df.drop(columns="hemisphere")
```

**Where you use it:** Lecture 18c removes a generated column before trying a second approach.

**Mistake to avoid:** Drop(index=5) removes label 5, not automatically the sixth current row.


<a id="function-isnumeric"></a>

### 12. series.str.isnumeric()

**What it is:** Checks each string for numeric characters. The str accessor applies a string operation to column entries.

**What we pass in:** No explicit arguments. The input is the receiving string-like Series. "25" passes, while "-25", "25.5", and "25 min" do not pass this character check.

**What comes back or changes:** A Boolean-like Series, with missing behavior depending on the input storage type.

```python
mask = trips["duration"].str.isnumeric()
```

**Where you use it:** Lecture 18b; Assignment 8(a); Quiz 5 C.

**Mistake to avoid:** It is not a parser for all valid signed/decimal numbers. The method is isnumeric, not is_numeric.


<a id="function-replace"></a>

### 13. series.replace(to_replace, value=...)

**What it is:** Replaces specified recorded cell values according to deliberate corrections or recoding choices.

**What we pass in:** Pass a dictionary old→new, or parallel lists as replace(corrupted,replacements). Each old list element corresponds to the replacement at the same position. Select the intended Series before calling it.

**What comes back or changes:** A corrected Series by default; assign it back to store the corrections.

```python
inventory["count"] = inventory["count"].replace(corrupted, replacements)
```

**Where you use it:** Lecture 18b; Assignment 8(a–b); Quiz 5 D.

**Mistake to avoid:** Replacement does not automatically convert all remaining text to a numeric dtype.


<a id="function-strreplace"></a>

### 14. string.replace(old, new) and series.str.replace(pat, repl, regex=False)

**What it is:** Changes characters within a string, unlike replacing a complete cell value with Series.replace.

**What we pass in:** For one Python string, old and new are substrings. For a Series string operation, pat is the substring/pattern, repl is the replacement text, and regex=False treats the pattern literally.

**What comes back or changes:** A new string or transformed Series; the original is not changed by an unassigned expression.

```python
column = "special-attack".replace("-","_")
clean_text = values.str.replace(",","",regex=False)
```

**Where you use it:** Assignment 9 stat labels; Lecture 20 time-class names; useful cleaning of thousands separators.

**Mistake to avoid:** Removing letters from eighteen does not recover its numeric value. Character editing needs a meaning-preserving rule.


<a id="function-tonumeric"></a>

### 15. pd.to_numeric(arg, errors="raise")

**What it is:** Parses recorded numeric forms into actual numeric values so arithmetic adds quantities rather than concatenating strings.

**What we pass in:** arg is the Series/sequence to parse. Errors="raise" (default) reports bad forms; errors="coerce" turns unparseable forms into missing values. Recover known meanings before coercing.

**What comes back or changes:** Numeric data, retaining a Series form when given a Series.

```python
inventory["count"] = pd.to_numeric(inventory["count"])
```

**Where you use it:** Lecture 18b; Assignment 8(a); Quiz 5 D.

**Mistake to avoid:** Coercion can lower a total or change a mean by discarding quantities that were recoverable.


<a id="function-unique"></a>

### 16. pd.unique(values), series.unique(), series.nunique(dropna=True)

**What it is:** The first two return distinct observed values. Nunique counts how many distinct values exist.

**What we pass in:** Pd.unique receives a sequence/Series. The method forms use their receiver. Nunique accepts dropna=False if missingness should count as a distinct value; the default excludes it.

**What comes back or changes:** An array-like collection of distinct values, or a scalar count from nunique.

```python
bad_values = pd.unique(bad_rows["duration"])
number_of_players = ratings["username"].nunique()
```

**Where you use it:** Quiz 5 C, Lecture 19 IDs, Lecture 21 distinct players.

**Mistake to avoid:** Distinct values are not frequency counts and are not necessarily sorted. Repeated observations can belong to one distinct person.


<a id="function-missing"></a>

### 17. pd.isna(value), series.isna(), series.notna()

**What it is:** Checks whether information is missing. This is different from testing whether a numeric value equals zero.

**What we pass in:** Pd.isna receives a scalar or array-like input. Series.isna/notna use the receiving column with no explicit argument.

**What comes back or changes:** A Boolean for a scalar or a Boolean-shaped result matching the array/Series.

```python
missing_rows = df[df["score"].isna()]
observed = df["score"].notna()
```

**Where you use it:** Cleaning, recoding guards, checking unmatched merges, optional JSON fields.

**Mistake to avoid:** Do not use == np.nan as an ordinary equality check.


<a id="function-dropna"></a>

### 18. series.dropna() and df.dropna(subset=..., how=...)

**What it is:** Removes missing entries or rows. It does not replace them with zero.

**What we pass in:** A Series uses its values with no explicit argument. A DataFrame can use subset to check only named columns; how="any" removes rows with any checked missing field and how="all" requires all checked fields missing.

**What comes back or changes:** A reduced Series/DataFrame by default.

```python
all_trigrams = hotels["trigrams"].explode().dropna()
```

**Where you use it:** Lab 9 removes missing entries produced when empty trigram lists explode.

**Mistake to avoid:** Dropping rows changes the analyzed population. Do not delete incomplete observations without deciding that is appropriate.


<a id="function-apply"></a>

### 19. Series.apply(func, args=(), **kwargs)

**What it is:** Runs a function on each Series entry in the scalar-function examples here and collects its returned answers.

**What we pass in:** func is the function object, not a call. Each cell becomes its first argument. Args is an optional tuple of additional positional inputs. Additional named parameters can be forwarded as keyword arguments.

**What comes back or changes:** Usually a Series retaining the index in these examples. The returned values, not printed messages, populate it.

```python
groups = cars["mpg"].apply(mileage_group)
scaled = scores.apply(lambda x: x * 2)
```

**Where you use it:** Lecture 18c; Quiz 5 G; Assignment 8; Lab 9 list transformations.

**Mistake to avoid:** A cell can be a list: lower_list receives one whole list per review. Do not assume every input cell is a scalar number.


<a id="function-map"></a>

### 20. Index.map(func) and Series.map(mapping_or_func)

**What it is:** Transforms labels when called on an Index, or values when called on a Series. A mapping associates known keys with replacements.

**What we pass in:** Index.map receives a function applied to each index label. Series.map accepts a function or dictionary; dictionary keys not present produce missing values.

**What comes back or changes:** Transformed labels/values. A prefix predicate mapped over an index gives one Boolean per label.

```python
mask = tri_probs.index.map(check_for_prefix)
regions = states.map(state_to_region)
```

**Where you use it:** Lab 9 trigram-label selection; useful dictionary recoding extension.

**Mistake to avoid:** Tri_probs contains probability VALUES, while its INDEX contains trigrams. Apply to the values is not the same as map over those labels.


<a id="function-cut"></a>

### 21. pd.cut(x, bins, labels=..., right=True, include_lowest=False)

**What it is:** Classifies numeric measurements into intervals. An interval is a range assigned a category label.

**What we pass in:** x is numeric data. Bins is an ordered list of edges. Labels has one label per interval, one fewer than edges. Right=True includes each upper endpoint; False includes lower endpoints. Include_lowest=True includes the first finite left edge too.

**What comes back or changes:** Categorical classifications; uncovered or missing inputs receive missing categories.

```python
levels = pd.cut(scores, [-np.inf,20,40,np.inf], labels=["Low","Medium","High"], right=True)
```

**Where you use it:** Lecture 18c; Assignment 8(d); Quiz 5 G.

**Mistake to avoid:** Exactly 20 is Low and exactly 40 Medium here. Infinite edges cover finite values but do not validate their real-world plausibility.


<a id="function-groupby"></a>

### 22. df.groupby(by, as_index=True, dropna=..., observed=..., sort=...)

**What it is:** Collects observations sharing specified key values, preparing operations such as one mean per shop.

**What we pass in:** By is a column label or list of labels. As_index controls whether group labels become the output index. Dropna controls missing group keys. Observed controls unused categorical groups. Sort concerns key ordering, not ranking by computed measurements.

**What comes back or changes:** A GroupBy object. A summary still needs a measurement and operation.

```python
groups = results.groupby(["raceId","constructorId"])
```

**Where you use it:** Lecture 19; Assignment 8(e–g); Quiz 5 F; Lecture 21 GM summaries.

**Mistake to avoid:** A two-key group means one combination of both keys. Do not group only by one when the summary describes both.


<a id="function-agg"></a>

### 23. Series/DataFrame/GroupBy.agg(...)

**What it is:** Calculates one or several summary statistics. The form of the argument determines which columns and operations are used.

**What we pass in:** A Series can receive ["mean","max"]. A DataFrame can receive a dictionary mapping columns to operations, with axis choosing down rows (0) or across columns (1). Grouped named arguments take output_name=(input_column,operation), where operation is a recognized string or function object.

**What comes back or changes:** A scalar, Series, or DataFrame depending on input/form. Grouped named aggregation gives output columns named by the keywords.

```python
summary = sales.groupby("shop").agg(total=("amount","sum"), average=("amount","mean"))
```

**Where you use it:** Lecture 19 and Assignment 8(f–g); Lecture 20/21 summaries.

**Mistake to avoid:** Ungrouped named aggregation has a different layout. Inspect index and columns rather than assuming one universal output shape.


<a id="function-mean"></a>

### 24. Series/GroupBy.mean() and np.mean(values)

**What it is:** Calculates an arithmetic average: sum of included measurements divided by their number.

**What we pass in:** Series/GroupBy use the receiver; numeric Pandas means normally skip missing values. Np.mean receives an array-like input, with optional axis for a multidimensional array; ordinary NumPy mean does not automatically ignore NaN.

**What comes back or changes:** One mean for a Series/array or a mean per group/axis.

```python
regional = votes.groupby("region")["total_votes"].mean()
```

**Where you use it:** Quiz 5 F; Assignment 8(e–g); Lab 8 regression; lecture summaries.

**Mistake to avoid:** The row unit defines the denominator. Mean county votes is not mean state total, and mean of ratios is not generally ratio of totals.


<a id="function-sum"></a>

### 25. Series/GroupBy.sum(), np.sum(values), and built-in sum(iterable)

**What it is:** Adds numeric quantities; adding Booleans counts True cases because True contributes one.

**What we pass in:** Series/GroupBy use receiving values; NumPy/built-in forms receive an array or iterable. An optional axis selects the direction for array/table operations. Pandas normally skips missing values under its default policy.

**What comes back or changes:** A total, or totals per group/axis.

```python
total_units = inventory["count"].sum()
num_high = (ratings >= 4.5).sum()
```

**Where you use it:** Quiz 5 D; Assignment 8(f–g); normalizing Lab 9 probabilities.

**Mistake to avoid:** Summing unparsed strings can concatenate text. A total is not a row count or a mean.


<a id="function-countsize"></a>

### 26. GroupBy.size() and Series/GroupBy.count()

**What it is:** Size counts rows; count counts recorded, nonmissing entries in the selected measurements.

**What we pass in:** These use their receiver, with no value/threshold argument in the common calls here. In named agg, use "size" or "count" as the operation string.

**What comes back or changes:** A count overall or per group. A three-row group with one missing score has size 3 but score count 2.

```python
rows = groups.size()
recorded = groups["score"].count()
```

**Where you use it:** Understanding Lecture 19/21 appearances and players; avoiding count versus quantity mistakes in Quiz 5 D.

**Mistake to avoid:** Neither operation adds the numeric inventory units; use sum for that.


<a id="function-minmax"></a>

### 27. Series/GroupBy.min(), max(); built-in min(...) and max(...)

**What it is:** Finds smallest/largest values. For dates, max identifies the most recent recorded timestamp.

**What we pass in:** Series/GroupBy use the receiver. Built-in min/max accept a sequence or multiple comparable arguments. Min(proposed,100) chooses the cap when proposed is larger than 100.

**What comes back or changes:** An extreme value, or one per group. It is not the position of that value.

```python
latest_game = games["end_time"].max()
capped = min(proposed,100)
```

**Where you use it:** Lecture 19 summaries; Lecture 21 newest date; Lab 8 split sizes.

**Mistake to avoid:** Dates should be comparable datetime values before asking which is latest. A maximum is different from a row index.


<a id="function-std"></a>

### 28. series.std(ddof=1) and np.std(values, ddof=0)

**What it is:** Describes how dispersed measurements are around their mean.

**What we pass in:** Pass values to NumPy; a Series uses its own values. Ddof changes the denominator adjustment. Pandas sample std defaults to 1; NumPy defaults to 0.

**What comes back or changes:** A standard deviation or per-group deviations.

```python
spread = scores.std()
population_spread = np.std(scores, ddof=0)
```

**Where you use it:** Lecture 19 grouped statistics; connection to earlier simulation labs.

**Mistake to avoid:** A one-observation group has no defined sample std. Spread of outcomes is not the same as uncertainty in their mean.


<a id="function-sortvalues"></a>

### 29. series.sort_values(ascending=...) and df.sort_values(by=..., ascending=...)

**What it is:** Orders rows by measurement values. It is a ranking operation, not grouping or an automatic index reset.

**What we pass in:** A DataFrame needs by, a label or list of labels. A Series already has one value sequence, so no by label is needed. Ascending=True is low-to-high; False is high-to-low. A list of directions can match multiple sort keys.

**What comes back or changes:** A sorted Series/DataFrame by default.

```python
top = ratings.sort_values("rating", ascending=False).iloc[:5]
```

**Where you use it:** Lecture 19 top drivers; Lecture 21 top Blitz ratings; Lab 8 chains.

**Mistake to avoid:** Sorting one detached Series does not retain every other column. Sort the whole table for top-five complete observations.


<a id="function-round"></a>

### 30. series/df.round(decimals=...) and round(number, ndigits=...)

**What it is:** Rounds numeric values to the requested decimal place.

**What we pass in:** Pandas receives the number of decimal places, or a per-column mapping for a DataFrame. Built-in round receives a number and optional ndigits. A format such as :.2f instead creates a displayed string with fixed decimal places.

**What comes back or changes:** Rounded numeric data; fixed trailing zeroes are not guaranteed by numeric storage alone.

```python
summary = summary.round(2)
text = f"{12.5:.2f}"
```

**Where you use it:** Assignment 8(f), Lecture 20 win percentages, Lecture 21 summaries/timing.

**Mistake to avoid:** Round the statistic the question asks for; rounding inputs early can alter the final answer.


<a id="function-valuecounts"></a>

### 31. series.value_counts(normalize=False, sort=True, ascending=False, dropna=True)

**What it is:** Counts how often each different value occurs. With normalize=True it gives proportions instead of raw counts.

**What we pass in:** The receiver supplies observations. Normalize chooses counts versus fractions; sort requests frequency ranking; ascending chooses its direction; dropna chooses whether missing values enter the count/denominator.

**What comes back or changes:** A Series with categories in its index and counts/proportions in its values.

```python
probabilities = all_trigrams.value_counts(normalize=True)
percentages = 100 * results.value_counts(normalize=True)
```

**Where you use it:** Lab 9 trigram model; Lecture 21 outcomes/platforms; recoding checks.

**Mistake to avoid:** A selected top-ten subset normally does not sum to one. The denominator is all included counted observations.


<a id="function-all"></a>

### 32. series.all() and all(iterable)

**What it is:** Reduces several Boolean answers to one: True only when every checked condition is true.

**What we pass in:** A Boolean Series uses its values; built-in all accepts an iterable of truth values. No threshold is passed to Series.all in these examples.

**What comes back or changes:** One Boolean.

```python
assert (df_white["white_username"] == username).all()
```

**Where you use it:** Lecture 21 tests; comparing apply and cut results.

**Mistake to avoid:** A bare if on a whole Boolean Series is ambiguous. Also, an empty collection can pass all, so test nonempty size separately when needed.


<a id="function-isin"></a>

### 33. series.isin(values)

**What it is:** Checks each entry against a collection of permitted or already-known values.

**What we pass in:** Values is a list, set, Series, or similar collection. The receiving Series contains the entries to test.

**What comes back or changes:** A Boolean Series aligned with the receiver.

```python
new_mask = ~df_new["url"].isin(df_old["url"])
```

**Where you use it:** Lecture 21 preservation/new-game tests.

**Mistake to avoid:** The ~ operator reverses the Boolean mask. Comparing two Series with == is not the same membership question.


<a id="function-astype"></a>

### 34. series.astype(dtype)

**What it is:** Requests an explicit storage-type conversion for values that already follow the intended representation.

**What we pass in:** dtype can be int, float, str, or a supported dtype description. For a DataFrame a mapping can specify types per column.

**What comes back or changes:** Converted data; retain the result in the column if it should replace the old representation.

```python
df_old["time_control"] = df_old["time_control"].astype(str)
```

**Where you use it:** Lecture 20 F1 numeric strings; Lecture 21 old/new schema consistency.

**Mistake to avoid:** It does not interpret arbitrary corrupt words. Inspect or clean conversion failures instead of assuming dtype conversion supplies their meaning.


<a id="function-concat"></a>

### 35. pd.concat(objs, axis=0, ignore_index=False, join="outer")

**What it is:** Combines tables along an axis. The common course use stacks additional observations vertically.

**What we pass in:** Objs is a list/iterable of tables. Axis=0 adds rows; axis=1 combines columns aligned by index. Ignore_index=True renumbers row labels. Join controls which column/index labels are retained on the other axis; outer takes their union.

**What comes back or changes:** A new combined table, not an automatic change to the caller’s df variable.

```python
combined = pd.concat([df_old, df_new], ignore_index=True)
```

**Where you use it:** Lecture 21 updates; Quiz 5 B; Assignment 9(c).

**Mistake to avoid:** Concat neither matches identity keys like merge nor removes duplicates. A new schema label can add a mostly missing column.


<a id="function-duplicates"></a>

### 36. df.drop_duplicates(subset=..., keep="first")

**What it is:** Keeps one representative when multiple rows describe the same selected identity.

**What we pass in:** Subset names the columns defining duplicate identity, such as url. Keep="first" preserves the first stacked version; "last" preserves the last; False removes every duplicated group member.

**What comes back or changes:** A deduplicated DataFrame by default; retain its return.

```python
df_all = combined.drop_duplicates(subset="url", keep="first")
```

**Where you use it:** Lecture 21 game updates.

**Mistake to avoid:** Ignore_index in concat is not duplicate removal. Old-first plus keep=first preserves the old game version, even when a new version has changed details.


<a id="function-resetindex"></a>

### 37. df.reset_index(drop=False, inplace=False)

**What it is:** Moves index labels back into columns and creates a new ordinary index, or discards the old labels when requested.

**What we pass in:** Drop=True discards the old index instead of making it another data column. Inplace controls changing the receiver versus returning a new table.

**What comes back or changes:** A relabeled DataFrame, or None for in-place use.

```python
clean_labels = filtered.reset_index(drop=True)
```

**Where you use it:** Lecture 21 tracker initialization and deduplicated games; grouped-key merge preparation.

**Mistake to avoid:** Resetting labels does not change a game’s real identity or repair an incorrect merge key.


<a id="function-copy"></a>

### 38. df.copy() and list.copy()

**What it is:** Makes a separate container so a derived table/list can be changed without simply reusing the same container reference.

**What we pass in:** No explicit argument is needed for the ordinary examples. The receiver identifies what to copy.

**What comes back or changes:** A separate DataFrame/list container. Copy semantics for nested Python objects require care.

```python
df_white = df_all[df_all["white_username"] == username].copy()
```

**Where you use it:** Lecture 21 outcome recoding; useful for derived subsets.

**Mistake to avoid:** A shallow list copy does not clone the mutable objects stored inside it; the earlier Student simulation demonstrated that distinction.


<a id="function-tocsv"></a>

### 39. df.to_csv(path, index=True)

**What it is:** Writes a table as CSV text for reuse outside the current Python session.

**What we pass in:** Path is the destination filename. Index=False omits row labels; default True includes them. Other options are not needed for the class examples.

**What comes back or changes:** Writes the file; a supplied output path does not produce a new DataFrame return.

```python
df.to_csv("clean_data.csv", index=False)
```

**Where you use it:** Lecture 18b cleaned circuits; Lecture 21 updated ratings.

**Mistake to avoid:** Writing may replace an existing file. The exported index can reappear as an Unnamed column when re-read.


<a id="function-loads"></a>

### 40. json.loads(s)

**What it is:** Interprets JSON TEXT according to JSON syntax, producing the structure the text describes.

**What we pass in:** s is a string containing valid JSON, not a filename or an already-decoded dictionary.

**What comes back or changes:** A dict/list/scalar depending on the root structure. Invalid JSON raises JSONDecodeError.

```python
player = json.loads('{"name":"Ana","active":true}')
```

**Where you use it:** Lecture 20 introductory parsing.

**Mistake to avoid:** Python repr with single quotes or True is not automatically valid JSON.


<a id="function-dumps"></a>

### 41. json.dumps(obj, indent=...)

**What it is:** Serializes compatible Python data into JSON text. Serialization means expressing structured data as a storable/transmittable representation.

**What we pass in:** Obj is the dict/list/scalars to encode. Indent optionally adds readable indentation, such as four spaces.

**What comes back or changes:** A string. It does not open a file on its own.

```python
text = json.dumps({"name":"Ana","nickname":None}, indent=4)
```

**Where you use it:** Lecture 20 reverse conversion and readable output.

**Mistake to avoid:** Some Python types, such as timestamps, need an explicit representation; a round trip does not preserve every Python-specific type.


<a id="function-load"></a>

### 42. json.load(fp)

**What it is:** Reads and decodes JSON from an already-open file connection.

**What we pass in:** fp is a readable file object supplied by open, not the path string itself.

**What comes back or changes:** Decoded dict/list/scalar.

```python
with open("data.json","r",encoding="utf-8") as file:
    data = json.load(file)
```

**Where you use it:** Lectures 20–21 local data/caches; Assignment 9 offline fixtures.

**Mistake to avoid:** Use loads for text already in a string, not load.


<a id="function-dump"></a>

### 43. json.dump(obj, fp, indent=...)

**What it is:** Encodes Python data and writes the JSON to an open output file.

**What we pass in:** Obj is compatible data; fp is a writable file connection. Indent optionally controls visual formatting.

**What comes back or changes:** Writes as an effect and returns None; it does not return the JSON string.

```python
with open("output.json","w",encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

**Where you use it:** Lecture 20 save examples; Lecture 21 save_cache; Assignment 9 inspection output.

**Mistake to avoid:** Do not assign dump’s None return as if it were the saved data.


<a id="function-open"></a>

### 44. open(file, mode="r", encoding=...) with a with block

**What it is:** Opens a connection for reading/writing a file. With closes it after its indented block, including on an error.

**What we pass in:** File is a path. Mode r reads; w writes and replaces existing contents. Encoding="utf-8" states the character encoding for text. As file names the connection in the block.

**What comes back or changes:** A file object. The decoded data variable can remain available after the file closes.

```python
with open("data.json","r",encoding="utf-8") as file:
    text = file.read()
```

**Where you use it:** Lecture 20 files, Lecture 21 cache persistence, Assignment 9 saved dictionaries.

**Mistake to avoid:** With is Python syntax, not a function. Opening an output with w is not a harmless read.


<a id="function-read"></a>

### 45. file.read(size=...) and file.closed

**What it is:** Read retrieves text from an open text file. Closed is an attribute reporting whether the connection is closed.

**What we pass in:** No size reads remaining contents; an optional size limits the number of characters in text mode. The file must be open for reading.

**What comes back or changes:** A text string, not parsed JSON.

```python
text = file.read()
# json.loads(text) would then decode it
```

**Where you use it:** Lecture 20 two-step reading before the shorter json.load form.

**Mistake to avoid:** A second read at end-of-file can be empty because the connection’s reading position advanced.


<a id="function-dictget"></a>

### 46. dictionary.get(key, default=None)

**What it is:** Looks up a key without raising KeyError when the key is absent.

**What we pass in:** Key is the label to look up. Default is the value to return ONLY if the key is absent; omitting it gives None.

**What comes back or changes:** The stored value or fallback.

```python
accuracies = game.get("accuracies", {})
white_accuracy = accuracies.get("white")
```

**Where you use it:** Lecture 20 missing fields; Lecture 21 streaming platforms; cached JSON handling.

**Mistake to avoid:** A key that exists with value None does not trigger the default. Null, missing key, and empty list are distinct states.


<a id="function-keys"></a>

### 47. dictionary.keys(), dictionary.values(), dictionary.items()

**What it is:** Expose dictionary labels, stored values, or paired key/value entries so you can inspect or iterate them.

**What we pass in:** No explicit arguments; the receiving dictionary supplies the data.

**What comes back or changes:** Iterable views into the dictionary, not necessarily materialized lists.

```python
for name, url in people.items():
    print(name, url)
```

**Where you use it:** Lecture 20 inspecting levels; dictionaries of people, URLs, or kwargs.

**Mistake to avoid:** Keys are only from the current level. Nested values may have their own keys.


<a id="function-appendextend"></a>

### 48. list.append(item) and list.extend(iterable)

**What it is:** Append adds one object. Extend adds each entry of a supplied sequence/iterable.

**What we pass in:** Append receives one row dictionary, tuple, or other item. Extend receives a sequence such as a list of row dictionaries or platform strings.

**What comes back or changes:** Both mutate the existing list and return None.

```python
rows.append({"name":"Ana"})
all_rows.extend(player_rows)
```

**Where you use it:** Lecture 20 flattening; Lecture 21 many-player rows/platforms; Lab 9 tokens/trigrams.

**Mistake to avoid:** Append(player_rows) adds the whole list as one nested entry. Do not assign rows=rows.append(...).


<a id="function-lowerstrip"></a>

### 49. string.lower() and string.strip()

**What it is:** Lower returns lowercase text. Strip removes surrounding whitespace, helping standardize recorded forms.

**What we pass in:** No argument is needed for these uses. Strip can optionally receive a set of characters to remove at either end, not an exact substring.

**What comes back or changes:** A new string.

```python
username = "  HIKARU  ".strip().lower()
```

**Where you use it:** Lecture 21 paths; Lab 9 normalization; useful cleaning extension.

**Mistake to avoid:** A list of words has no string lower method; call lower on its strings or apply a list-transforming function.


<a id="function-datetime"></a>

### 50. pd.to_datetime(arg, unit=..., utc=...)

**What it is:** Converts recorded dates/timestamps into datetime-like values that support chronological comparison and date components.

**What we pass in:** Arg is the scalar/Series to interpret. Unit="s" tells it numeric values are Unix seconds, not another scale. Utc=True is an optional request for UTC-aware values; choose timezone policy explicitly when needed.

**What comes back or changes:** A Timestamp or datetime-like array/Series depending on input.

```python
df["end_time"] = pd.to_datetime(df["end_time"], unit="s")
```

**Where you use it:** Lectures 20–21 games and rating dates.

**Mistake to avoid:** Conversion alone is not a statement that naive timestamps represent the user’s local timezone.


<a id="function-timestamp"></a>

### 51. Timestamp date components and pd.Timestamp.today()

**What it is:** A Timestamp is a date/time value. Its year/month components identify which archive to request.

**What we pass in:** Year and month are attributes, not calls. Today() obtains the current date/time; an explicit tz can set its intended zone.

**What comes back or changes:** Integer year/month components or a Timestamp from today.

```python
latest = df_old["end_time"].max()
year, month = latest.year, latest.month
```

**Where you use it:** Lecture 21 archive updating.

**Mistake to avoid:** Comparing month numbers alone misses year changes and long gaps; a general updater must cover year/month pairs.


<a id="function-request"></a>

### 52. requests.get(url, headers=..., params=..., timeout=...)

**What it is:** Asks an HTTP server for a resource. In the quiz, setup substitutes a local saved-response implementation with a similar call shape.

**What we pass in:** Url is a full address. Headers is a metadata dictionary, including User-Agent. Params optionally supplies query-string values. Timeout optionally limits waiting under Requests semantics; it is not a guaranteed total duration for all work.

**What comes back or changes:** A response object, not decoded JSON. Network failures can instead raise exceptions.

```python
response = requests.get(url, headers=HEADERS)
```

**Where you use it:** Lecture 21; Quiz 5 A/B; Assignment 9(a,c).

**Mistake to avoid:** The User-Agent identifies the program; it is not the person’s username. Lecture client paths and full URLs are different inputs.


<a id="function-response"></a>

### 53. response.status_code and response.json()

**What it is:** Status_code describes the received HTTP response. Json() decodes its body into Python data.

**What we pass in:** Status_code is read with no call. Json() usually needs no explicit arguments for the expected course responses.

**What comes back or changes:** An integer status; decoded dict/list/scalar from json().

```python
if response.status_code == 200:
    data = response.json()
```

**Where you use it:** Lecture 21; Quiz 5 A/B; Assignment 9.

**Mistake to avoid:** A decoded error dictionary is not successful person data. Json without parentheses is a method object. A 200 body can still fail decoding.


<a id="function-sleep"></a>

### 54. time.sleep(secs)

**What it is:** Pauses the program before continuing to its next statement.

**What we pass in:** Secs is the number of seconds to pause; fractional values such as 0.5 mean half a second.

**What comes back or changes:** None after the pause.

```python
time.sleep(0.5)
```

**Where you use it:** Lecture 21 and Assignment 9 client pacing; F1 pagination.

**Mistake to avoid:** A pause does not guarantee compliance with every API’s current limits and is not a fetch or cache lookup.


<a id="function-time"></a>

### 55. time.time()

**What it is:** Reads a time value in seconds so two readings can be subtracted to estimate elapsed time.

**What we pass in:** No explicit arguments.

**What comes back or changes:** A numeric seconds value.

```python
start = time.time()
# work happens here
elapsed = time.time() - start
```

**Where you use it:** Lecture 21 compares cached and uncached calls.

**Mistake to avoid:** Elapsed time includes program overhead and pauses; it is not pure server/network latency.


<a id="function-sample"></a>

### 56. random.seed(a) and random.sample(population, k)

**What it is:** Seed initializes Python’s random sequence. Sample chooses k entries without replacement.

**What we pass in:** A is a seed such as 185. Population is the sequence of available GMs. K is the number requested and cannot exceed population length for this sampling rule.

**What comes back or changes:** Seed returns None; sample returns a list.

```python
random.seed(185)
gm_sample = random.sample(gm_usernames, 100)
```

**Where you use it:** Lecture 21 GM exercise.

**Mistake to avoid:** Seeding Python random does not seed NumPy’s separate generators. Same seed requires the same sequence of calls for the same sample.


<a id="function-printdisplay"></a>

### 57. print(*objects, sep=" ", end="\n") and display(*objects)

**What it is:** Present results to the reader. Print writes text; notebook display can render rich tables and figures.

**What we pass in:** Supply the objects to show. Print’s sep controls separation between objects; end controls what follows them. Display receives objects for the notebook renderer.

**What comes back or changes:** Usually None; displaying an answer is not returning it from your function.

```python
print("Rows:", len(df))
display(df.head())
```

**Where you use it:** Every notebook’s inspection and tests.

**Mistake to avoid:** A function that prints a label but returns nothing gives apply None values.


<a id="function-typehelp"></a>

### 58. type(obj), isinstance(obj, classinfo), and help(obj)

**What it is:** Type tells you an object’s exact class; isinstance checks membership including subclasses; help shows documentation.

**What we pass in:** Supply the object being inspected. Isinstance also needs the expected class or tuple of classes. Help can receive a callable or documented topic.

**What comes back or changes:** Type returns a class; isinstance a Boolean; help presents documentation and normally returns None.

```python
print(type(response))
assert isinstance(person, dict)
help(pd.merge)
```

**Where you use it:** All lectures; constructor/subclass reasoning in Lab 8.

**Mistake to avoid:** An object’s printed appearance alone is not its type. A subclass can be an isinstance of a parent without having exactly the parent type.


<a id="function-length"></a>

### 59. len(obj), list(iterable), set(iterable), sorted(iterable)

**What it is:** Len counts contained entries, list materializes ordered entries, set keeps distinct hashable entries, and sorted returns entries in sorted order.

**What we pass in:** Pass a container/iterable. Len(dict) counts top-level keys; len(DataFrame) counts rows. Sorted optionally takes reverse=True or a key function.

**What comes back or changes:** An integer count, new list, set, or sorted list respectively.

```python
names = list(people.keys())
unique_names = set(names)
ordered = sorted(unique_names)
```

**Where you use it:** Lecture 19/21 and tests; Lab 8 threshold enumeration.

**Mistake to avoid:** Set removes order information; do not use it when resident order must match the source list.


<a id="function-rangezipenum"></a>

### 60. range(start, stop, step), zip(...), enumerate(iterable, start=0)

**What it is:** Provide iteration positions, corresponding entries from several inputs, or position/value pairs.

**What we pass in:** Range uses an excluded stop and optional step. Zip receives sequences to traverse together and stops at the shortest by default. Enumerate receives one iterable plus the first counter value.

**What comes back or changes:** Iterable objects used by for loops, not completed tables.

```python
for i, entry in enumerate(abilities, start=1):
    print(i, entry)
```

**Where you use it:** Lab 9 sliding windows; Assignment 9 ability columns; Lecture 19 lazy-iteration analogy; Lab 8 guesses versus labels.

**Mistake to avoid:** Enumerate counters are not automatically a table’s index labels. Zip is consumed as an iterator; range can be traversed again.


<a id="function-scalarcasts"></a>

### 61. int(value), float(value), str(value), abs(value)

**What it is:** Convert compatible values to integer/float/text, or find the nonnegative magnitude of a number.

**What we pass in:** Pass one value. Int parses an integer text such as "479"; float parses decimal text; str makes a textual representation; abs accepts signed numeric data.

**What comes back or changes:** A scalar converted value or magnitude.

```python
total = int(page["MRData"]["total"])
gap = abs(80 - 90)
```

**Where you use it:** Lecture 21 pagination and schema reasoning; useful comparison checks.

**Mistake to avoid:** Casting is not a correction for arbitrary corrupt data. Int of a float truncates rather than rounds.


<a id="function-findall"></a>

### 62. series.str.findall(pat, flags=0)

**What it is:** Finds every substring matching a regular-expression pattern in each string and returns a list of matches for each input.

**What we pass in:** Pat is the pattern text. In [A-Za-z']+, brackets specify permitted characters, ranges specify ASCII letters, apostrophe permits contractions, and + means one or more consecutive matches. Flags optionally changes matching behavior.

**What comes back or changes:** A Series of lists of matched token strings in the Lab 9 pattern.

```python
tokens = hotels["review"].str.findall("[A-Za-z']+")
```

**Where you use it:** Lab 9 tokenization.

**Mistake to avoid:** This pattern is not a complete tokenizer for all languages, punctuation, or accented characters.


<a id="function-explode"></a>

### 63. series.explode(ignore_index=False)

**What it is:** Turns each list-valued cell into one output entry per element, changing the unit from reviews to occurrences.

**What we pass in:** The receiving Series contains lists. Ignore_index=True optionally creates new sequential labels; default False retains/repeats the originating review labels.

**What comes back or changes:** A longer Series, with a missing entry for an empty list.

```python
all_trigrams = hotels["trigrams"].explode().dropna()
```

**Where you use it:** Lab 9 trigram occurrence table.

**Mistake to avoid:** Empty list output needs handling before counting. Repeated index labels can be valid provenance, not accidental duplicate observations.


<a id="function-array"></a>

### 64. np.array(object, dtype=...)

**What it is:** Builds a NumPy numerical array so arithmetic can act element by element.

**What we pass in:** Object is a sequence such as [1,2,3]. Dtype optionally requests the numeric storage type.

**What comes back or changes:** An ndarray with a shape and dtype.

```python
x = np.array([1.,2.,3.])
```

**Where you use it:** Lab 8 regression background inherited from Lab 7.

**Mistake to avoid:** A Python list multiplied by 2 repeats entries; an array multiplied by 2 scales them.


<a id="function-zeros"></a>

### 65. np.zeros(shape, dtype=...)

**What it is:** Allocates an array filled with zero, ready for columns or accumulated predictions.

**What we pass in:** Shape is an integer length or tuple such as (m,n). Dtype is optional; the standard numeric example uses floating-point zeros.

**What comes back or changes:** A new array with the requested dimensions.

```python
A = np.zeros((len(x), len(functions)))
predictions = np.zeros(x.shape)
```

**Where you use it:** Lab 8 OrdinaryLeastSquares.

**Mistake to avoid:** Rows of A are observations; columns are basis functions. Reversing dimensions changes the mathematical problem.


<a id="function-linspace"></a>

### 66. np.linspace(start, stop, num=50)

**What it is:** Generates evenly spaced numbers for sample inputs or a smooth plotted curve.

**What we pass in:** Start and stop are numerical endpoints; num is how many values to create. The standard form includes both endpoints.

**What comes back or changes:** A numeric array.

```python
x = np.linspace(-np.pi, np.pi, 20)
```

**Where you use it:** Lab 8 regression sample data/background.

**Mistake to avoid:** Num is a count, not a step size; range and linspace express different rules.


<a id="function-trigmath"></a>

### 67. np.sin(x), np.cos(x), np.sqrt(x)

**What it is:** Compute sine, cosine, or square root on numerical scalars/arrays/compatible Series.

**What we pass in:** X is the input measurement. Trigonometric angles are in radians. Sqrt expects a nonnegative real input for ordinary real-valued results.

**What comes back or changes:** Element-wise numerical values of compatible shape.

```python
y = -1 + 2*np.cos(x) + np.sin(x)
root = np.sqrt(4)
```

**Where you use it:** Lab 8 basis functions; Lecture 19 NumPy operation example.

**Mistake to avoid:** These are not aggregation operations: sin of a column does not summarize it into one mean.


<a id="function-solve"></a>

### 68. numpy.linalg.solve(a, b), array.T, and @

**What it is:** Solve finds the coefficients satisfying a linear system. T transposes an array, and @ performs matrix multiplication.

**What we pass in:** A is a square nonsingular coefficient matrix; b is a compatible right-hand-side vector/matrix. In the regression normal equations, pass A.T@A and A.T@y.

**What comes back or changes:** A solution vector/matrix; invalid/singular systems can raise a linear-algebra error.

```python
coefficients = la.solve(A.T @ A, A.T @ y)
```

**Where you use it:** Lab 8 fitted-regression parent class.

**Mistake to avoid:** Matrix @ is different from element-wise *. Repeated/dependent basis columns can make the system singular.


<a id="function-barh"></a>

### 69. plt.barh(y, width, ...)

**What it is:** Draws horizontal bars: one bar per supplied category/position.

**What we pass in:** Y supplies category names/positions; width supplies matching numeric bar lengths. Label/color are optional presentation arguments.

**What comes back or changes:** A bar container and changes to the current Matplotlib figure.

```python
plt.barh(platform_counts.index, platform_counts.values)
```

**Where you use it:** Lecture 20 rating comparison; Lecture 21 streaming-platform counts.

**Mistake to avoid:** The function draws the numbers supplied; it does not count categories or calculate probabilities for you.


<a id="function-seriesplot"></a>

### 70. series.plot(kind=..., figsize=..., ...)

**What it is:** Draws a Pandas Series using its index as category labels and values as plotted measurements in the lab’s bar example.

**What we pass in:** Kind="bar" chooses vertical bars. Figsize=(12,4) sets width/height in inches. Other presentation settings can be supplied, but counts/probabilities must already be computed.

**What comes back or changes:** A Matplotlib axes object for the created plot.

```python
top_15.plot(kind="bar", figsize=(12,4))
```

**Where you use it:** Lab 9 top trigram probability plot.

**Mistake to avoid:** Selecting head(15) does not make those 15 probabilities sum to one.


<a id="function-plotlabels"></a>

### 71. plt.xlabel(text), plt.ylabel(text), plt.title(text)

**What it is:** Labels an existing plot so readers know which quantities and population it represents.

**What we pass in:** Pass label/title strings. These describe already-plotted data; they do not change measurement units or calculations.

**What comes back or changes:** Text objects attached to the current axes.

```python
plt.xlabel("Number of GMs")
plt.ylabel("Platform")
plt.title("Observed streaming platforms")
```

**Where you use it:** Lecture 20/21 charts and Lab 9 probability chart.

**Mistake to avoid:** A frequency count is not a probability just because the axis is labeled Probability.


<a id="function-plotlimits"></a>

### 72. plt.xlim(left, right) and plt.xticks(rotation=...)

**What it is:** Xlim changes displayed x-axis limits. Xticks can adjust tick positions/labels or their appearance.

**What we pass in:** Left/right are numeric display bounds for xlim. Rotation is an angle in degrees for tick-label text.

**What comes back or changes:** Axis presentation settings/objects; the underlying table is unchanged.

```python
plt.xlim(3000,3550)
plt.xticks(rotation=45)
```

**Where you use it:** Lecture 20 Blitz ratings; Lab 9 long tuple labels.

**Mistake to avoid:** Truncating an axis changes what the picture emphasizes, not the stored values.


<a id="function-show"></a>

### 73. plt.show()

**What it is:** Displays the figure(s) assembled by previous plotting calls.

**What we pass in:** No explicit argument is needed for these notebook uses.

**What comes back or changes:** Normally None after displaying; not a DataFrame or probability distribution.

```python
plt.show()
```

**Where you use it:** Lecture 20 and Lab 9 plots.

**Mistake to avoid:** Call after adding all components that belong on the same figure.


<a id="function-attrs"></a>

### 74. Common attributes and operators: shape, columns, index, values, dtype, status_code

**What it is:** Attributes expose stored/descriptive information rather than requiring an ordinary method call. Operators express selection, comparison, or arithmetic.

**What we pass in:** Df.shape is (rows,columns); columns lists column labels; index holds row labels; Series.values supplies underlying values; dtype/dtypes describe storage. Array.T transposes; .year/.month are timestamp components. Np.nan/np.inf are constants.

**What comes back or changes:** Values or metadata, not automatically a newly calculated statistic.

```python
n_rows = df.shape[0]
labels = tri_probs.index
heights = tri_probs.values
```

**Where you use it:** All relevant notebooks.

**Mistake to avoid:** Do not put () after every attribute. [] selects entries; ** squares; ~ reverses a Boolean mask; parentheses around element-wise comparisons are important with & and |.


<a id="function-syntax"></a>

### 75. def, return, lambda, for, if, continue, break, try/except, assert, *, **kwargs

**What it is:** These are Python syntax constructs, not library functions. They define reusable behavior and control which statements run.

**What we pass in:** Def names parameters; lambda makes an expression-based function; return supplies its result and exits it; for consumes an iterable; if checks a Boolean; continue advances a loop; break exits a loop; except handles a named exception. Assert receives a condition and optional message. A bare * makes following parameters keyword-only; **kwargs collects keyword inputs in a dict.

**What comes back or changes:** Behavior depends on the construct; a function with no return produces None.

```python
def count_high(values):
    return (values >= 4.5).sum()
assert len(df) > 0, "need observations"
```

**Where you use it:** Every lecture and task; Lecture 19 func(**kwargs) illustrates named aggregation arguments.

**Mistake to avoid:** Return inside the resident loop stops after one person. Assertions can be disabled under optimization, so they are the course check mechanism rather than an unconditional application security boundary.


<a id="function-hemisphere"></a>

### 76. check_hemisphere(lat), mileage_group(mpg), group_party(party), get_region(state)

**What it is:** Small scalar transformations that express a domain rule before Series.apply repeats it.

**What we pass in:** Pass ONE latitude/mpg number or ONE party/state string. A custom get_region uses a mapping and explicit unknown-state fallback. These names are functions you define, not built-in Pandas features.

**What comes back or changes:** One category string or a deliberately chosen missing/unknown result.

```python
def check_hemisphere(lat):
    if pd.isna(lat):
        return None
    return "South" if lat <= 0 else "North"
```

**Where you use it:** Lecture 18c recoding exercises; Assignment 8 categories; Quiz 5 G.

**Mistake to avoid:** An else branch can misclassify missing numeric inputs unless you check missingness first.


<a id="function-customagg"></a>

### 77. count_unique(col) and count_high_ratings(ratings)

**What it is:** User-defined aggregators: each reduces one group’s Series to one scalar statistic.

**What we pass in:** Col/ratings is the whole selected Series for ONE group. Count_unique uses nunique; count_high_ratings compares entries with the inclusive 4.5 threshold and sums Booleans.

**What comes back or changes:** A numeric count.

```python
def count_unique(col):
    return col.nunique()
```

**Where you use it:** Lecture 19 custom aggregation; Assignment 8(g).

**Mistake to avoid:** A scalar transformation for apply and a group aggregator receive different input shapes.


<a id="function-statsrows"></a>

### 78. stats_to_rows(username, stats)

**What it is:** Flattens a nested player-stats dictionary into one row per selected time control.

**What we pass in:** Username is the label to put on each row; stats is an already-decoded dictionary. The lecture loops over its selected bullet/blitz/rapid controls and reads last/best/record fields.

**What comes back or changes:** A LIST of row dictionaries, potentially several per player.

```python
player_rows = stats_to_rows("Hikaru", stats)
all_rows.extend(player_rows)
```

**Where you use it:** Lectures 20–21, tracker updates and GM summaries.

**Mistake to avoid:** One player need not equal one output row. An incomplete nested control can raise KeyError, so the GM exercise handles failed conversion.


<a id="function-gamerow"></a>

### 79. game_to_row(game)

**What it is:** Flattens ONE game dictionary into ONE fixed-schema row dictionary.

**What we pass in:** Game is a decoded game record, not an entire archive or URL. It contains white/black dictionaries and optional accuracies. Lecture 21’s version includes extra archive CSV columns.

**What comes back or changes:** One dictionary suitable for adding to a row list.

```python
row = game_to_row(archive["games"][0])
rows.append(row)
```

**Where you use it:** Lecture 20 exercises and Lecture 21 new-game updates.

**Mistake to avoid:** Pass one game from archive["games"], not the outer archive dictionary.


<a id="function-groupresult"></a>

### 80. group_result(result)

**What it is:** Maps the source’s detailed outcome codes into the exercise’s win/draw/loss categories.

**What we pass in:** Result is one string, such as win, repetition, or timeout. Win stays win; the explicit draw-code collection becomes draw; other codes become loss under the stated rule.

**What comes back or changes:** One result-category string.

```python
df_white["my_result"] = df_white["white_result"].apply(group_result)
```

**Where you use it:** Lecture 21 Exercise 3.

**Mistake to avoid:** Use black_result for games where your selected player is black; the white outcome is not always your outcome.


<a id="function-fetchfunc"></a>

### 81. standalone get_json(url)

**What it is:** Fetches a FULL URL using the lecture’s surrounding headers/cache and reuses a saved answer when available.

**What we pass in:** Url is a complete address. This simple function relies on surrounding cache and HEADERS variables; it is different from the class method that accepts a path.

**What comes back or changes:** Decoded data or None for a handled non-200 response; may also update cache.

```python
stats = get_json("https://api.chess.com/pub/player/hikaru/stats")
```

**Where you use it:** Lecture 21 before the class is introduced.

**Mistake to avoid:** A function name reused in another class need not have the same parameter contract.


<a id="function-chessconstructor"></a>

### 82. ChessComClient(user_agent, sleep_seconds=0.5)

**What it is:** Creates a client object that keeps related fetching state together.

**What we pass in:** User_agent is identifying text used in headers. Sleep_seconds is the delay after actual requests. You do not pass self; Python supplies the new instance to __init__. BASE_URL is class-level information, while each instance gets its own cache and counter.

**What comes back or changes:** A client instance, with cache={}, num_requests=0, headers, and the configured delay.

```python
client = ChessComClient("DATASCI185 study client", sleep_seconds=0.5)
```

**Where you use it:** Lecture 21 class-based retrieval.

**Mistake to avoid:** Sharing one client shares its state; constructing a new client starts a new in-memory cache unless you load one.


<a id="function-chessget"></a>

### 83. ChessComClient.get_json(path, use_cache=True)

**What it is:** Obtains data using the object’s base URL, headers, pause, cache, and request count.

**What we pass in:** Path is relative to BASE_URL, e.g. /player/hikaru/stats. Use_cache is a Boolean: True permits a hit; False forces a request. Self is implicitly the receiving client.

**What comes back or changes:** Decoded answer or None for handled unsuccessful status. Real calls increment the counter; hits return before calling/counting/pausing. Successful forced calls overwrite the cached URL value.

```python
stats = client.get_json("/player/hikaru/stats", use_cache=False)
```

**Where you use it:** Lecture 21 and inherited archive/streaming clients.

**Mistake to avoid:** Passing a full URL duplicates the base. Cache length counts distinct stored URLs, not requests.


<a id="function-profiles"></a>

### 84. client.get_profile(username, use_cache=True) and get_stats(username, use_cache=True)

**What it is:** Convenience methods that construct a route and delegate to the same client’s get_json.

**What we pass in:** Username is a player string; it is lowercased for the path. Use_cache forwards the freshness choice to the underlying fetching method.

**What comes back or changes:** Profile/stats data or the same failure signal as get_json.

```python
profile = client.get_profile("HIKARU")
stats = client.get_stats("Hikaru", use_cache=False)
```

**Where you use it:** Lecture 21 tracker and streaming examples.

**Mistake to avoid:** The two routes return different schemas; a profile working does not establish that stats exist.


<a id="function-cachepersist"></a>

### 85. client.save_cache(path) and client.load_cache(path)

**What it is:** Writes or restores the URL-to-decoded-answer dictionary between sessions.

**What we pass in:** Path is an output/input JSON filename. Save opens in writing mode; load opens in reading mode and replaces the current cache.

**What comes back or changes:** Normally None; save affects a file, load mutates the client’s cache.

```python
client.save_cache("my_cache.json")
client.load_cache("my_cache.json")
```

**Where you use it:** Lecture 21 persistence.

**Mistake to avoid:** Loading saved answers does not refresh remote data or imply the new client made those past requests.


<a id="function-clientcountstr"></a>

### 86. client.get_num_requests(), __str__(self)

**What it is:** The getter reports an object’s counter. __str__ supplies readable text when print/str represents that object.

**What we pass in:** No explicit argument beyond the receiving object for the getter. Python supplies self when invoking the methods. __str__ must return text.

**What comes back or changes:** An integer from the getter; a string from __str__. Neither is a network request.

```python
print(client)
count = client.get_num_requests()
```

**Where you use it:** Lecture 21 ChessComClient; Assignment 9 PokeClient; Quiz 5 SwapiClient.

**Mistake to avoid:** Print does not calculate new requests; it reports stored state. Printing inside __str__ instead of returning a string breaks its contract.


<a id="function-gamesclient"></a>

### 87. MyChessComClient(...), get_games(username, year, month, use_cache=True)

**What it is:** The child class inherits the existing client behavior and adds a method that builds a monthly archive path.

**What we pass in:** Construction inherits user_agent/sleep_seconds. Get_games receives a username string, integer year, integer month, and cache flag. The month format :02d pads 3 to 03.

**What comes back or changes:** Archive dictionary or handled failure None.

```python
archive = my_client.get_games("HIKARU", 2026, 3, use_cache=False)
```

**Where you use it:** Lecture 21 Exercise 1 and game updates.

**Mistake to avoid:** Return self.get_json(...) so the caller receives the dictionary. Defining a new instance does not upgrade older instances to new methods.


<a id="function-trackerinit"></a>

### 88. RatingsTracker(client, csv_path)

**What it is:** Creates an object containing a client and a table of current ratings. This is composition: the tracker has a client.

**What we pass in:** Client is an existing compatible client OBJECT, not its class name. Csv_path locates the initial ratings table. The lecture removes daily rows to match the converter’s selected controls.

**What comes back or changes:** A tracker instance with its own ratings table and a reference to the passed client.

```python
tracker = RatingsTracker(client, "chess_clean_data/ratings_start.csv")
```

**Where you use it:** Lecture 21 updating data.

**Mistake to avoid:** Creating another detached client inside unrelated code would not use the state of the client you passed.


<a id="function-trackerget"></a>

### 89. tracker.get_ratings() and tracker.get_usernames()

**What it is:** Return the stored table or the distinct player names currently represented in it.

**What we pass in:** No explicit arguments; the tracker supplies its state.

**What comes back or changes:** The actual DataFrame reference from get_ratings, or a list of unique names from get_usernames.

```python
table = tracker.get_ratings()
names = tracker.get_usernames()
```

**Where you use it:** Lecture 21 inspection, duplicate prevention, refresh loop.

**Mistake to avoid:** Get_ratings does not return a protective copy in the lecture implementation; modifying that table can affect the tracker.


<a id="function-addplayer"></a>

### 90. tracker.add_player(username)

**What it is:** Fetches stats, converts row dictionaries, and adds them to the tracker’s own stored table.

**What we pass in:** Username is one name string. The method uses self.client and checks existing tracked names and failed fetches.

**What comes back or changes:** Normally None; its purpose is mutation of self.ratings, not returning a table to assign as the tracker.

```python
tracker.add_player("nihalsarin")
```

**Where you use it:** Lecture 21 demonstration of adding a new player.

**Mistake to avoid:** Do not write tracker=tracker.add_player(...); that replaces the tracker variable with None.


<a id="function-refresh"></a>

### 91. tracker.refresh()

**What it is:** Requests fresh stats for tracked players, compares old/new ratings, and replaces the stored snapshot.

**What we pass in:** No explicit arguments. It uses the stored client and calls get_stats with use_cache=False. Comparison keys are username and time_class.

**What comes back or changes:** A comparison DataFrame with before/after/change, or None if no new rows were available; it also mutates self.ratings.

```python
changes = tracker.refresh()
```

**Where you use it:** Lecture 21 snapshot update.

**Mistake to avoid:** The original partial-failure behavior can omit failed players from the replacement table even though the left-joined comparison retains old keys.


<a id="function-streaming"></a>

### 92. StreamingClient(...), get_streaming_platforms(username)

**What it is:** The subclass adds a profile-to-platform-list method while inheriting the earlier client/archive methods.

**What we pass in:** Construction inherits the client inputs. The method receives one username and calls get_profile. It loops over profile.get("streaming_platforms",[]) and extracts each type.

**What comes back or changes:** A list of platform strings; [] for a valid profile without platforms; None for a failed profile fetch.

```python
platforms = my_client.get_streaming_platforms("Hikaru")
```

**Where you use it:** Lecture 21 Exercise 5.

**Mistake to avoid:** A list of lists must be flattened before counting strings. No platforms and unsuccessful fetch are different outcomes.


<a id="function-season"></a>

### 93. get_season_results(season)

**What it is:** Collects all response pages for a season by repeating requests with increasing offsets.

**What we pass in:** Season is an integer year such as 2025. The function uses headers/pause, a page size of 100 for the exercise, and total parsed from response metadata.

**What comes back or changes:** A list of page dictionaries, not already a flat results DataFrame.

```python
pages = get_season_results(2025)
```

**Where you use it:** Lecture 21 F1 Exercise 7.

**Mistake to avoid:** One page is not a whole season. Flatten page→race→result, and do not assume each race appears on exactly one page.


<a id="function-residents"></a>

### 94. get_resident_names(url)

**What it is:** A function you write that fetches a planet and then each resident record linked in it.

**What we pass in:** Url is one FULL planet URL. The fetched residents field is a list of URL strings; each needs another request to obtain its name.

**What comes back or changes:** A list of resident names in original resident-list order under the successful-input task.

```python
names = get_resident_names(planet_url)
```

**Where you use it:** Quiz 5 A; relates to Assignment 9 following ability links.

**Mistake to avoid:** Return after the loop. Returning inside stops after one resident. An empty residents list should produce [].


<a id="function-swapiinit"></a>

### 95. SwapiClient(user_agent), get_json(url)

**What it is:** Creates a quiz client with headers and an actual-request counter; its get_json fetches FULL URLs and has NO cache.

**What we pass in:** Constructor receives identifying text. Method receives a full URL, uses self.headers, increments self.num_requests, checks the status, then decodes JSON on success.

**What comes back or changes:** A client instance from construction; dictionary or None from get_json.

```python
client = SwapiClient("DATASCI185 practice")
person = client.get_json(person_url)
```

**Where you use it:** Quiz 5 B Part 1.

**Mistake to avoid:** Do not copy the lecture’s path-only/cache assumptions blindly: they change this quiz class’s expected behavior.


<a id="function-addperson"></a>

### 96. SwapiClient.add_person(df, url)

**What it is:** Fetches a person and their first listed film, converts the information to one row, and adds it to a returned table.

**What we pass in:** Df is the existing DataFrame, possibly empty. Url is the person’s full URL. Both person and film should be requested through self.get_json so both count.

**What comes back or changes:** A DataFrame with one added row on success. The caller must retain this return. A failure policy can preserve the old table.

```python
df_people = client.add_person(df_people, person_url)
```

**Where you use it:** Quiz 5 B Part 2.

**Mistake to avoid:** Two successful people mean four counted calls without caching. First film means first LIST entry, not an independent earliest-date sort.


<a id="function-pokerow"></a>

### 97. pokemon_to_row(pokemon)

**What it is:** Extracts one Pokémon’s scalar/optional fields and named statistics into a consistent row schema.

**What we pass in:** Pokemon is one already-decoded dictionary. Types and abilities are lists; hidden abilities remain None in their requested original position. Stat-name hyphens are standardized to underscores.

**What comes back or changes:** One row dictionary, not a complete DataFrame.

```python
pikachu_row = pokemon_to_row(pikachu)
one_row = pd.DataFrame([pikachu_row])
```

**Where you use it:** Assignment 9(b), directly reinforcing Lecture 20.

**Mistake to avoid:** An absent/hidden second ability is not shifted away by compacting later abilities. Check list lengths before indexing optional slots.


<a id="function-pokeclient"></a>

### 98. PokeClient(user_agent, sleep_seconds=0.2), get_json(path, use_cache=True), add_pokemon(df,name)

**What it is:** The assignment’s client applies the same cache/request-state pattern and returns tables with Pokémon rows added.

**What we pass in:** User_agent identifies the program; sleep_seconds sets the pause. Get_json receives a relative path and cache flag. Add_pokemon receives an existing table and one Pokémon name, then delegates conversion to pokemon_to_row.

**What comes back or changes:** Client instance, decoded data/None, or a returned extended DataFrame depending on the call.

```python
client = PokeClient("DATASCI185 practice")
df = client.add_pokemon(df, "pikachu")
```

**Where you use it:** Assignment 9(c); Lecture 21 client/flattening/table composition.

**Mistake to avoid:** Retain add_pokemon’s return. A failure guard should not replace the existing table with None unintentionally.


<a id="function-setup"></a>

### 99. Quiz setup: question_c(), question_d(), question_e(), CachedResponse, get_from_cache(url, headers=None, **kwargs)

**What it is:** Course-provided helpers create randomized test tables and response-like objects backed by saved files.

**What we pass in:** Question helpers need no arguments. C makes trips; D makes inventory and two parallel correction lists; E makes region lookup. Get_from_cache accepts a full URL and requests-like optional inputs; CachedResponse stores status and loads the matching saved JSON.

**What comes back or changes:** C returns a DataFrame; D returns a three-element tuple to unpack; E returns a DataFrame. The fetch substitute returns a response-like object with status_code/json().

```python
inventory, corrupted, replacements = question_d()
df_region = question_e()
```

**Where you use it:** Practice Quiz 5 setup cells.

**Mistake to avoid:** Run setup before using generated names. Fictional cached URLs are not promises of live endpoints. These helpers are not standard Pandas/Requests features.


<a id="function-lowerlist"></a>

### 100. lower_list(words)

**What it is:** A user-defined transformer that makes a new lowercase word list.

**What we pass in:** Words is ONE list of strings, obtained from ONE review cell after findall.

**What comes back or changes:** A list of lowercase strings.

```python
def lower_list(words):
    return [word.lower() for word in words]
hotels["tokens"] = hotels["tokens"].apply(lower_list)
```

**Where you use it:** Lab 9 Exercise 1.

**Mistake to avoid:** Do not call words.lower(): words is a list, not a string. Missing review handling belongs before assuming a token list.


<a id="function-trigrams"></a>

### 101. get_trigrams(words)

**What it is:** Builds overlapping three-token windows within one review, preserving their order.

**What we pass in:** Words is one ordered token list. Starting positions stop before the last two tokens so i+2 remains valid.

**What comes back or changes:** A list of three-string tuples, or [] if fewer than three tokens.

```python
def get_trigrams(words):
    return [(words[i],words[i+1],words[i+2]) for i in range(len(words)-2)]
```

**Where you use it:** Lab 9 Exercise 2.

**Mistake to avoid:** Do not concatenate all reviews’ tokens first, or you create windows crossing unrelated review boundaries.


<a id="function-prefix"></a>

### 102. check_for_prefix(trigram)

**What it is:** Checks whether one trigram begins with the chosen two-word prefix.

**What we pass in:** Trigram is a tuple of three word strings. The notebook’s function reads prefix from the surrounding scope, e.g. ("the","room"). Trigram[:2] is the first-two-word tuple.

**What comes back or changes:** One Boolean.

```python
prefix = ("the","room")
def check_for_prefix(trigram):
    return trigram[:2] == prefix
```

**Where you use it:** Lab 9 prefix-conditioned next-word prediction.

**Mistake to avoid:** Map it over tri_probs.index, not probability floats. A mask must describe the same observations/labels it selects.


<a id="function-super"></a>

### 103. super() and super().__init__(...)

**What it is:** Accesses the next inherited implementation for this same object, letting a subclass reuse parent behavior.

**What we pass in:** Ordinary zero-argument super is used inside a class method definition. Supply the parent method’s required inputs, but not self again.

**What comes back or changes:** A delegating object from super; the parent initializer initializes the SAME instance and returns None.

```python
super().__init__([lambda x:1.0, lambda x:x])
```

**Where you use it:** Lab 8 subclass initialization and ModelBuilder overrides.

**Mistake to avoid:** Defining a child __init__ does not automatically run the parent initializer. Super does not construct a separate parent object.


<a id="function-ols"></a>

### 104. OrdinaryLeastSquares(function_list), fit(x,y), predict(x)

**What it is:** The model stores basis functions, learns coefficients during fitting, then uses them for predictions.

**What we pass in:** Function_list is a list of callable basis functions, not evaluated arrays. Fit receives matching numeric input/target arrays. Predict receives a NumPy array under the lab’s stated assumption.

**What comes back or changes:** Construction returns a model. Original fit stores coefficients and returns None; Lab 8’s chaining version returns self. Predict returns an array of predicted values.

```python
model = OrdinaryLeastSquares([lambda x:1.0, np.cos, np.sin])
model.fit(x,y)
predicted = model.predict(x)
```

**Where you use it:** Lab 8’s connection to Lab 7 and chained return values.

**Mistake to avoid:** Predict before fit has no learned coefficients. A chain requires fit to return the model, not None.


<a id="function-slr"></a>

### 105. SimpleLinearRegression(), compute_r_squared()

**What it is:** A subclass fixes the basis to constant and x, reuses fitting/prediction, and measures explained variation for the simple fitted line.

**What we pass in:** The constructor needs no explicit arguments. Fit(x,y) is inherited. Compute_r_squared uses stored fitted x/y data and needs no explicit arguments.

**What comes back or changes:** A model from construction; R-squared as a scalar when requested after fitting.

```python
line = SimpleLinearRegression()
line.fit(x,y)
r2 = line.compute_r_squared()
```

**Where you use it:** Lab 8 super example/background.

**Mistake to avoid:** Constant inputs/outputs can make the denominator zero. A cached R-squared must be invalidated when the model is refitted.


<a id="function-builder"></a>

### 106. ModelBuilder(), add_feature(feature), set_hyperparameter(name,value), show()

**What it is:** Collects chosen input features and user settings. A feature is a measured input; a hyperparameter is a configuration selected before learning.

**What we pass in:** Construction uses no explicit arguments. Add_feature receives a feature-name string. Set_hyperparameter receives a setting key and value. Show receives none and prints configuration.

**What comes back or changes:** Builder methods return self, the same object, enabling consecutive calls.

```python
builder = ModelBuilder()
builder.add_feature("age").set_hyperparameter("min_samples",1).show()
```

**Where you use it:** Lab 8 method chaining.

**Mistake to avoid:** Returning self does not copy the object. A constructor must not explicitly return self.


<a id="function-tree"></a>

### 107. DecisionTreeBuilder(), train(rows,labels), predict(row), show()

**What it is:** The child builder learns one feature-threshold question predicting 1 above the threshold and 0 otherwise.

**What we pass in:** Train receives rows as lists of feature values plus a matching list of 0/1 labels. Predict receives ONE row, in the feature order configured with add_feature. Min_samples is stored as a hyperparameter restricting each side’s training size.

**What comes back or changes:** Train/show return self; predict returns a numeric class. Rule stores (feature_index,threshold).

```python
tree = DecisionTreeBuilder()
tree.add_feature("hours_studied")
tree.train([[1],[2],[5],[6]],[0,0,1,1])
answer = tree.predict([4])
```

**Where you use it:** Lab 8 combines super, overrides, state, and chaining.

**Mistake to avoid:** Duplicate-feature branches must also return self. A nonexistent valid split leaves rule=None; do not unpack it as a learned tuple.


<a id="worked-applications"></a>

## Worked applications: explain the inputs before composing the calls

### 1. Quiz 5 C: diagnose only casual riders

The input trips is a DataFrame with rider_type and duration. Each duration is recorded as a string. We need a subset of rows satisfying TWO conditions, then distinct problematic strings.

```python
bad = trips.query("rider_type == 'casual' and duration.str.isnumeric() == False")
values = pd.unique(bad["duration"])
```

Query takes a condition STRING, not the string casual alone. Rider_type names a column; 'casual' names a string value. Isnumeric is called on each duration via .str and returns True/False. The false test selects character-nonnumeric forms. Selecting bad["duration"] gives the resulting Series, and unique receives that Series and returns distinct values. Nothing here repairs the data; it answers the diagnostic question. Negative/decimal strings failing this predicate are not proof they are meaningless quantities.

### 2. Quiz 5 D: recover quantities, then calculate a total

Inventory is the existing table. Corrupted and replacements are supplied lists; changing hardcoded literal strings would not adapt to a new randomized run.

```python
inventory["count"] = inventory["count"].replace(corrupted, replacements)
inventory["count"] = pd.to_numeric(inventory["count"])
total = inventory["count"].sum()
```

Replace receives TWO corresponding lists. It returns a corrected Series, assigned back into the same table. To_numeric receives that corrected Series and returns numeric data. Sum receives no explicit input because the quantity Series is its receiver. It adds units; len(inventory) would count item records, while count() would count observed entries. Coercing recoverable values to missing could make the total wrong without raising an error.

### 3. Quiz 5 E–F: attach regions, then define the mean correctly

Votes contains county/candidate observations. Regions has one lookup row per state. State is the shared key, and the election observations are the rows we must preserve.

```python
merged = pd.merge(votes, regions, on="state", how="left")
merged = merged[["region","state","county","candidate","total_votes"]]
howie = merged.query("candidate == 'Howie Hawkins'")
regional_mean = howie.groupby("region")["total_votes"].mean()
```

Merge's left/right inputs are DataFrames. On describes matching; how describes retained rows; the list selection afterward enforces column order. Query retains one candidate before averaging. Groupby receives the grouping-column NAME, then selecting total_votes identifies the measurement. Mean is called with no explicit data because those groups carry their selected data already. Output is a Series indexed by region. Each input row is a county/candidate observation, so this is not average state total. The practice quiz's instruction referring F to question C is a typo; use the merge from E.

### 4. Quiz 5 G: explain the rule to apply and to cut

Input is one numeric mpg column. The boundaries are Low<=20, Medium>20 and <=34, High>34.

```python
def mileage_group(mpg):
    if pd.isna(mpg):
        return None
    if mpg <= 20:
        return "Low mileage"
    if mpg <= 34:
        return "Medium mileage"
    return "High mileage"

cars["via_apply"] = cars["mpg"].apply(mileage_group)
cars["via_cut"] = pd.cut(cars["mpg"], [-np.inf,20,34,np.inf],
    labels=["Low mileage","Medium mileage","High mileage"], right=True)
```

Apply receives the callable; it supplies one mpg at a time and collects the returned label. Cut receives the whole numerical Series and interval edges. Labels correspond to intervals, not edge values. Right=True includes upper edges, so 20 is Low and 34 is Medium. These are two required implementations, not alternatives when the question requests both. Missing-value handling prevents an unobserved score falling through to High.

### 5. Quiz 5 A–B: URLs, responses, decoded records, and counters

Planet_url is a string. Requests.get takes it plus the headers dictionary. Response_planet is a response object. Status_code is an attribute; json() decodes the body.

```python
response_planet = requests.get(planet_url, headers=HEADERS)
status_planet = response_planet.status_code
planet = response_planet.json()
```

The selected valid quiz URL has a cached response after setup. In a general function, check status before assuming success fields. Planet["residents"] is a list of URL strings: fetch each one, decode the response, append the name, return after the loop. A list of URLs is not a list of already-fetched people.

For B, add_person accepts a table and PERSON URL. It calls self.get_json on that URL, then on person["films"][0]. The first result is a person dictionary and the second a film dictionary. Row stores person fields plus the film title. Pd.DataFrame([row]) means one row; concat takes [old_table,new_row_table] and returns their vertically stacked result. Retain it in the caller. Two valid people need four counted calls because SwapiClient does not cache. Copying the lecture client's cache would change this contract.

### 6. Assignment 8: ratios and custom aggregations

Wage_level is a categorical grouping column created with cut. Cost_per_rating is calculated PER PLAYER first, then averaged within each wage category. The output statistic is mean(wage/rating), not sum(wage)/sum(rating); those can differ sharply.

For sales, the tuple `total_units=("Units Sold","sum")` means the output column name is total_units, the input measurement is Units Sold, and the operation is sum. Mean_revenue chooses mean on Revenue ($), not sum. For branch ratings, a custom function receives the whole feedback Series for ONE branch and returns `(ratings>=4.5).sum()`. Passing the function object lets agg supply each branch’s data. Calling it with no data before agg fails.

### 7. Assignment 9(a–c): one Pokémon dictionary becomes a table row

The original Pokémon request produces a response, then a dict. Abilities is a list; each entry contains an inner ability dictionary. The URL field points to another resource that must be fetched separately. Pokemon_to_row receives ONE decoded Pokémon dictionary, initializes optional columns, fills visible ability slots without compacting hidden ones, and adds named stats.

PokeClient.get_json receives a PATH rather than a full URL, handles cache/state, and returns decoded data. Add_pokemon receives an existing table and name. After conversion it returns concat's table. The caller's assignment `df = client.add_pokemon(df,name)` retains the added row. This separates obtaining, converting, and storing information so you can test each part offline.

### 8. Lab 9: probability is a count divided by a specified total

Review is one text string. Findall(pattern) returns its token list. Lower_list receives that list and returns standardized strings. Get_trigrams receives the list and returns three-word tuples. Explode makes one row per tuple occurrence; dropna removes rows caused by empty lists. Value_counts returns counts indexed by distinct trigrams; normalize=True divides by total occurrences.

Now the trigrams are INDEX LABELS, not the probability VALUES. Index.map(check_for_prefix) asks the predicate about each label; applying the predicate to probability floats asks it about the wrong kind of input. Select matching-prefix probabilities, then divide by their sum to condition on that prefix.

If (the,room,was), (the,room,is), (the,room,had) occur 6,3,1 times in 100 overall occurrences, overall probabilities are .06,.03,.01. Their sum .10 is the prefix mass. Dividing by .10 yields .6,.3,.1: probabilities AMONG the ten matching occurrences. Normalize all prefix matches before displaying just the top few. If no matches exist, do not divide by zero or select a nonexistent first candidate.

### 9. Lab 8: what is returned determines whether the next dot works

Model.fit mutates learned coefficients. In its original form it returns None; chaining `.predict` on that return fails. Adding return self returns the same fitted model, not a copy, making the next method call possible. The parent constructor receives function objects in a list; fit supplies x to each function to create a design-matrix column. Its inputs are numeric training arrays; predict receives numerical inputs and returns a prediction array.

Builder methods return self because they configure an object; predict returns a number because the caller needs an answer. Super reuses a parent method for that same instance. The DecisionTreeBuilder override must return self even when skipping a duplicate feature, or the failure only appears on certain input branches. Training tries thresholds and uses row/label pairs to calculate accuracy. Min_samples concerns observations on BOTH sides of a split, not the total training size.


## What was checked

Every distinct callable name and named class/function definition in the scoped original code cells has an entry above, and prose-required operations were included explicitly. This is course coverage, not a claim to explain every option in entire external libraries. Examples use local/cached data or isolated test inputs; live API behavior and later vectorization material are not established by these notes.
