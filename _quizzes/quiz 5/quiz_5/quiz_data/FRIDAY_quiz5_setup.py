"""
Quiz 5 set-up script.  DO NOT CHANGE.

The set-up cells for Questions (A) and (B) run this script with
    %run quiz_data/FRIDAY_quiz5_setup.py

It does three things:
  - It replaces requests.get with a function that reads saved copies of
    the Zelda API's JSON from the folder quiz_data/quiz_cache instead of
    the internet. A url with no saved copy gets status code 404.
  - It defines HEADERS, the User-Agent to send with requests.
  - It defines
      places       a dictionary of every place, mapping its name to its url,
                   read from quiz_data/zelda_places.csv
      place_name   one place picked at random, and
      place_url    its url
      characters   a dictionary of 5 characters picked at random, mapping
                   each name to its url, read from quiz_data/zelda_characters.csv
    The random picks are different every time this script runs.
"""

import json
import os
import random

import pandas as pd
import numpy as np
import requests

CACHE_FOLDER = "quiz_data/quiz_cache"
BASE_URL = "https://zelda.fanapis.com/api/"

HEADERS = {"User-Agent": "DATASCI185 quiz (Emory University)"}


# ---------- read the API from the cache folder ----------

class CachedResponse:
    """Stands in for a response: reads the JSON saved in the cache folder instead of the internet."""

    def __init__(self, url):
        self.url = url
        # e.g. "https://zelda.fanapis.com/api/characters/5f6d186f246bd9a0809d63f9"
        #   -> "quiz_data/quiz_cache/characters_5f6d186f246bd9a0809d63f9.json"
        path = str(url).replace(BASE_URL, "").strip("/").replace("/", "_")
        self.file_name = CACHE_FOLDER + "/" + path + ".json"
        if str(url).startswith(BASE_URL) and os.path.exists(self.file_name):
            self.status_code = 200
        else:
            self.status_code = 404

    def __repr__(self):
        return f"<Response [{self.status_code}]>"

    def json(self):
        if self.status_code != 200:
            return {"success": False, "data": None}
        with open(self.file_name, "r", encoding = "utf-8") as file:
            return json.load(file)


def get_from_cache(url, headers = None, **kwargs):
    return CachedResponse(url)


requests.get = get_from_cache


# ---------- places, for Question (A) ----------

places_table = pd.read_csv("quiz_data/zelda_places.csv")

places = {}
for i in range(len(places_table)):
    places[places_table["name"][i]] = places_table["url"][i]

# one place picked at random: this changes every time this script runs
place_name = random.choice(list(places.keys()))
place_url = places[place_name]


# ---------- characters, for Question (B) ----------

characters_table = pd.read_csv("quiz_data/zelda_characters.csv")

all_characters = {}
for i in range(len(characters_table)):
    all_characters[characters_table["name"][i]] = characters_table["url"][i]

# 5 characters picked at random: this changes every time this script runs
characters = {}
for name in random.sample(list(all_characters.keys()), k = 5):
    characters[name] = all_characters[name]




############# data for question_c

def question_c():
    rng = np.random.default_rng()
    n_rows = 40

    wetland_species = ["Mallard", "Great Blue Heron", "Red-winged Blackbird", "Canada Goose", "Wood Duck"]
    forest_species = ["Northern Cardinal", "Carolina Wren", "Blue Jay", "Downy Woodpecker", "Tufted Titmouse"]

    def uncounted_entry():
        style = rng.choice(["X", "X", "many", "approx", "plus", "range", "comma"])
        v = int(rng.integers(5, 60))
        if style == "X":      return "X"
        if style == "many":   return "many"
        if style == "approx": return f"~{v}"
        if style == "plus":   return f"{v}+"
        if style == "range":  return f"{v}-{v + int(rng.integers(5, 15))}"
        return f"1,{int(rng.integers(0, 1000)):03d}"

    habitat = rng.choice(["wetland", "forest"], n_rows)
    while min((habitat == "wetland").sum(), (habitat == "forest").sum()) < 15:
        habitat = rng.choice(["wetland", "forest"], n_rows)

    species = [str(rng.choice(wetland_species if h == "wetland" else forest_species)) for h in habitat]

    # Start with every entry uncounted, then make roughly 40% of each habitat's rows exact counts
    obs_count = [uncounted_entry() for _ in range(n_rows)]
    for h in ["wetland", "forest"]:
        idx = np.where(habitat == h)[0]
        k = max(5, int(0.4 * len(idx)))
        for i in rng.choice(idx, k, replace=False):
            obs_count[i] = str(int(rng.integers(1, 40)))

    checklist = pd.DataFrame({
        "checklist_id": [f"C{i:02d}" for i in range(1, n_rows + 1)],
        "habitat": habitat,
        "species": species,
        "obs_count": obs_count,
    })
    return checklist




############# data for question_d

def question_d():
    formal_names = ["United Mexican States", "Republic of China", "People's Republic of China", "Hellenic Republic"]
    informal_names = ["Mexico", "Taiwan", "China", "Greece"]
    rng = np.random.default_rng()
    n_rows = 30


    other_countries = ["Canada", "Brazil", "Japan", "Kenya", "India", "France", "Australia"]
    country = list(formal_names) + list(informal_names)
    for _ in range(n_rows - len(country)):
        if rng.random() < 0.15:
            country.append(str(rng.choice(formal_names)))
        else:
            country.append(str(rng.choice(informal_names + other_countries)))
    rng.shuffle(country)

    number_words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
                    "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
                    "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]

    def messy_size(v, style):
        if style == "word":  return number_words[v]
        if style == "paren": return f"({v})"
        return f"{v} people"

    pairs = []
    while len(pairs) < 5:
        v = int(rng.integers(2, 21))
        s = messy_size(v, rng.choice(["word", "paren", "unit"]))
        if s not in [p[0] for p in pairs]:
            pairs.append((s, v))

    group_size = [str(int(x)) for x in rng.integers(2, 21, n_rows)]
    bad_idx = rng.choice(n_rows, 9, replace=False)
    bad_vals = pairs + [pairs[int(k)] for k in rng.choice(5, 4)]
    for i, (s, v) in zip(bad_idx, bad_vals):
        group_size[i] = s

    order = rng.permutation(5)
    corrupted    = [pairs[k][0] for k in order]
    replacements = [pairs[k][1] for k in order]

    tours = pd.DataFrame({
        "tour_id": [f"G{i:02d}" for i in range(1, n_rows + 1)],
        "country": country,
        "group_size": group_size,
    })
    return tours, corrupted, replacements


############# data for question_e

def question_e():
    rng = np.random.default_rng()
    n_rows = 40

    def generate_income():
        typical_size = rng.uniform(2, 5)                    
        magnitude = np.minimum(np.exp(rng.normal(typical_size, 2.5, n_rows)), 150_000)
        sign = np.where(rng.random(n_rows) < 0.3, -1, 1)     
        income = np.round(sign * magnitude, 1)

        special = rng.choice(n_rows, 4, replace=False)
        income[special[0]] = 0.0
        income[special[1]] = 100.0
        income[special[2]] = 0.0
        income[special[3]] = 100.0
        return income

    net_income = generate_income()
    while not ((net_income < 0).any() and (net_income > 100).any()):
        net_income = generate_income()

    letters = np.array(list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"))
    tickers = set()
    while len(tickers) < n_rows:
        tickers.add("".join(rng.choice(letters, int(rng.integers(3, 5)))))

    companies = pd.DataFrame({
        "ticker": sorted(tickers),
        "sector": rng.choice(["Tech", "Retail", "Energy", "Healthcare", "Finance"], n_rows),
        "net_income": net_income,
    })
    return companies