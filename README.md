# TrackCheck 🎧

[View Live App]https://trackcheck-alg6cs4ffth6qbywhkuaog.streamlit.app/

# TrackCheck 🎧

TrackCheck is a music listening data analyser built with Python. I created it to explore how music listening data can be organised, analysed and presented visually.

With TrackCheck, users can see their total plays, find their most-played songs and artists, compare music genres, and view listening trends over time.

## Dashboard Preview

![TrackCheck Dashboard](dashboard.png)

## What it can do

- Show total plays and number of song records.
- Find the most-played song and top artist.
- Show how often different artists and genres are played.
- Display charts for artist and genre play counts.
- Show listening activity over time.
- Filter results by artist and genre.
- Allow users to upload their own CSV files.
- Check and clean uploaded data.

## Built with

- **Python** – main programming language.
- **Pandas** – working with and analysing the dataset.
- **Matplotlib** – creating charts.
- **Streamlit** – building the dashboard.

## Project Structure

```text
trackcheck/
├── app.py
├── analysis.py
├── test_analysis.py
├── requirements.txt
├── README.md
└── data/
    └── music_data.csv
```

## Running the project

First, install the required libraries:

```bash
py -m pip install -r requirements.txt
```

Then start the dashboard:

```bash
py -m streamlit run app.py
```

## Using your own data

TrackCheck comes with a sample dataset, but you can upload your own CSV file.

Your CSV should contain these columns:

- `song`
- `artist`
- `genre`
- `plays`
- `date`

## About the project

I built TrackCheck as a way to practise Python, data analysis and visualisation while working on something related to music.

## Running the tests

To test the data-cleaning functions, run:

```bash
py test_analysis.py
```

The tests check:
- Data cleaning
- Invalid play counts
- Duplicate records
- Missing columns
- Empty datasets
