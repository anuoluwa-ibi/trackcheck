import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from analysis import clean_data

data = pd.read_csv("data/music_data.csv")

st.set_page_config(
    page_title="TrackCheck",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 TrackCheck")
st.caption("Your personal music listening analytics dashboard.")
st.divider()

st.sidebar.title("🎧 TrackCheck")
st.sidebar.write("Music Analytics Dashboard")

uploaded_file = st.sidebar.file_uploader(
    "Upload your music data",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        data = clean_data(pd.read_csv(uploaded_file))
        st.sidebar.success("Dataset loaded successfully!")
    except (ValueError, pd.errors.ParserError) as error:
        st.sidebar.error(str(error))
        st.stop()
else:
    data = clean_data(data)

selected_artist = st.sidebar.selectbox(
    "Select an Artist",
    ["All Artists"] + list(data["artist"].unique())
)

selected_genre = st.sidebar.selectbox(
    "Select a Genre",
    ["All Genres"] + list(data["genre"].unique())
)

if selected_artist == "All Artists":
    filtered_data = data
else:
    filtered_data = data[data["artist"] == selected_artist]

if selected_genre != "All Genres":
    filtered_data = filtered_data[
        filtered_data["genre"] == selected_genre
    ]

st.subheader("Your Music Listening Data Analyser")
st.write(
    "Explore your listening habits, discover your top artists "
    "and analyse your favourite music genres."
)

st.subheader("Our Music Dataset")
st.dataframe(filtered_data)

st.subheader("Listening Statistics")
st.caption("A quick overview of your listening activity.")

total_plays = filtered_data["plays"].sum()
total_songs = len(filtered_data)
top_artist = filtered_data.groupby("artist")["plays"].sum().idxmax()
top_song = filtered_data.loc[filtered_data["plays"].idxmax(), "song"]
top_genre = filtered_data.groupby("genre")["plays"].sum().idxmax()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Plays", total_plays)

with col2:
    st.metric("Total Songs", total_songs)

with col3:
    st.metric("Top Artist", top_artist)

col4, col5 = st.columns(2)

with col4:
    st.metric("Most Played Song", top_song)

with col5:
    st.metric("Top Genre", top_genre)

st.divider()

st.subheader("Artist Listening Breakdown")

artist_plays = filtered_data.groupby("artist")["plays"].sum()
artist_plays = artist_plays.sort_values(ascending=False)

st.dataframe(artist_plays)
st.divider()

st.subheader("Artist Play Count Chart")

fig, ax = plt.subplots()

ax.bar(artist_plays.index, artist_plays.values)

ax.set_xlabel("Artists")
ax.set_ylabel("Total Plays")
ax.set_title("Total Plays by Artist")

st.pyplot(fig)
st.divider()

st.subheader("Genre Listening Breakdown")

genre_plays = filtered_data.groupby("genre")["plays"].sum()
genre_plays = genre_plays.sort_values(ascending=False)

st.dataframe(genre_plays)
st.divider()

st.subheader("Genre Play Count Chart")

fig, ax = plt.subplots()

ax.bar(genre_plays.index, genre_plays.values)

ax.set_xlabel("Genres")
ax.set_ylabel("Total Plays")
ax.set_title("Total Plays by Genre")

st.pyplot(fig)
st.divider()

st.subheader("Listening Trends Over Time")
data["date"] = pd.to_datetime(data["date"])
daily_plays = filtered_data.groupby("date")["plays"].sum()

fig, ax = plt.subplots()
ax.plot(daily_plays.index, daily_plays.values)

ax.set_xlabel("Date")
ax.set_ylabel("Total Plays")
ax.set_title("Daily Listening Activity")

plt.xticks(rotation=45)
st.pyplot(fig)
st.divider()