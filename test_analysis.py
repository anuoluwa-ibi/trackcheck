import pandas as pd
from analysis import clean_data

data = pd.read_csv("data/music_data.csv")

cleaned_data = clean_data(data)

print(cleaned_data)

print("\nTotal records:", len(cleaned_data))
print("Total plays:", cleaned_data["plays"].sum())

print("\nTesting invalid play counts...")

test_data = pd.DataFrame({
    "song": ["Song A", "Song B"],
    "artist": ["Artist A", "Artist B"],
    "genre": ["Pop", "Afrobeats"],
    "plays": [20, "invalid"],
    "date": ["2026-01-05", "2026-01-06"]
})

cleaned_test = clean_data(test_data)

print(cleaned_test)

print("\nTesting duplicate removal...")

duplicate_data = pd.DataFrame({
    "song": ["Rush", "Rush"],
    "artist": ["Ayra Starr", "Ayra Starr"],
    "genre": ["Afrobeats", "Afrobeats"],
    "plays": [45, 45],
    "date": ["2026-01-05", "2026-01-05"]
})

cleaned_duplicates = clean_data(duplicate_data)

print(cleaned_duplicates)
print("Records remaining:", len(cleaned_duplicates))

print("\nTesting missing columns...")

invalid_data = pd.DataFrame({
    "song": ["Rush"],
    "artist": ["Ayra Starr"],
    "genre": ["Afrobeats"],
    "plays": [45]
})

try:
    clean_data(invalid_data)
except ValueError as error:
    print("Error caught:", error)

print("\nTesting empty dataset...")

empty_data = pd.DataFrame({
    "song": [None],
    "artist": [None],
    "genre": [None],
    "plays": [None],
    "date": [None]
})

try:
    clean_data(empty_data)
except ValueError as error:
    print("Error caught:", error)