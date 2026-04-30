import streamlit as st

st.set_page_config(page_title="Music Recommender", page_icon="🎧", layout="wide")

# 🎨 Custom CSS
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #1DB954, #191414);
}
.main {
    background: linear-gradient(135deg, #191414, #1DB954);
    border-radius: 15px;
    padding: 20px;
}
h1 {
    text-align: center;
    color: #1DB954;
}
.stButton>button {
    background-color: #1DB954;
    color: white;
    border-radius: 12px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}
.playlist-card {
    background-color: #282828;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    box-shadow: 2px 2px 10px black;
}
</style>
""", unsafe_allow_html=True)

# 🎵 Title
st.markdown("<h1>🎧 Mood-Based Playlist Recommender 🎶</h1>", unsafe_allow_html=True)
st.markdown("### ✨ Find music that matches your vibe!")

# 🎯 Inputs
col1, col2, col3 = st.columns(3)

with col1:
    mood = st.selectbox("😊 Mood", ["happy", "sad", "romantic", "party"])

with col2:
    lang = st.selectbox("🌐 Language", ["hindi", "marathi", "english"])

with col3:
    gen = st.selectbox("📅 Generation", ["90s", "early20s", "late20s"])

# 🎭 Emojis
mood_emoji = {"happy":"😄","sad":"😢","romantic":"❤️","party":"🥳"}
lang_emoji = {"hindi":"🇮🇳","marathi":"🌺","english":"🌍"}
gen_emoji = {"90s":"📼","early20s":"🎧","late20s":"🚀"}

# 🎵 ALL 36 PLAYLISTS
playlists = {
('happy','hindi','90s'):"https://open.spotify.com/playlist/1xb3x3lZEvfwm9tdeX1Drl",
('happy','hindi','early20s'):"https://open.spotify.com/playlist/48KfqAWfjAhGhokNaUg4UM",
('happy','hindi','late20s'):"https://open.spotify.com/playlist/48KfqAWfjAhGhokNaUg4UM",

('sad','hindi','90s'):"https://open.spotify.com/playlist/0zfCBiDemVce1myhumJuVJ",
('sad','hindi','early20s'):"https://open.spotify.com/playlist/36t2O4zR7M16MZLPEywpFj",
('sad','hindi','late20s'):"https://open.spotify.com/playlist/51M9K7OiPMqaRyYYzoJDoS",

('romantic','hindi','90s'):"https://open.spotify.com/playlist/6LY9WD2qj5EcKN95jbxHKU",
('romantic','hindi','early20s'):"https://open.spotify.com/playlist/3sImGtRU0hTAmy7MRDDOGc",
('romantic','hindi','late20s'):"https://open.spotify.com/playlist/0zc6Hq9OIAengtGG6a3lfs",

('party','hindi','90s'):"https://open.spotify.com/playlist/5p7AC0QoeFNg2KA9rtgpMm",
('party','hindi','early20s'):"https://open.spotify.com/playlist/4KmbjurdZrglOZH3rRAvAo",
('party','hindi','late20s'):"https://open.spotify.com/playlist/4rMjMB5J6mw8tRCOo2CFgY",

('happy','marathi','90s'):"https://open.spotify.com/playlist/315CsutgOgWIYkgeqyDuFr",
('happy','marathi','early20s'):"https://open.spotify.com/playlist/43Gmrw5sW2fS4UDeLdBrbR",
('happy','marathi','late20s'):"https://open.spotify.com/playlist/3nyh4kwsuHsTIedASCOhT7",

('sad','marathi','90s'):"https://open.spotify.com/playlist/7yeZpYvhr9lQ1XSehoKbSb",
('sad','marathi','early20s'):"https://open.spotify.com/playlist/1njcuK7i3zuocjYxBgMMgn",
('sad','marathi','late20s'):"https://open.spotify.com/playlist/7gqq82KCvKxcfk4q8oCwXr",

('romantic','marathi','90s'):"https://open.spotify.com/playlist/2vF5GvOM7PUud6yzg9IqDt",
('romantic','marathi','early20s'):"https://open.spotify.com/playlist/3EAJ4hGi9J3Acp8YbnnjEa",
('romantic','marathi','late20s'):"https://open.spotify.com/playlist/37i9dQZF1DWW8UKcWYfq9u",

('party','marathi','90s'):"https://open.spotify.com/playlist/4lNAGUCRn0dNG2hEllUpLr",
('party','marathi','early20s'):"https://open.spotify.com/album/6RdDbcjg0rby3wYMbMuzpG",
('party','marathi','late20s'):"https://open.spotify.com/playlist/37i9dQZF1DX32ZhGstc1pA",

('happy','english','90s'):"https://open.spotify.com/playlist/1SMBNfiDjNG6yG8BpgkQNY",
('happy','english','early20s'):"https://open.spotify.com/playlist/3o3u4tN2CtNvVRrebXmH0J",
('happy','english','late20s'):"https://open.spotify.com/playlist/3Cp6Rl57Hko6D9CvaSE4oJ",

('sad','english','90s'):"https://open.spotify.com/playlist/34Ye0GBV5NBHKqyZWUqT2k",
('sad','english','early20s'):"https://open.spotify.com/playlist/6iVkg4nHwqNjYumzcyboqA",
('sad','english','late20s'):"https://open.spotify.com/playlist/28l89T4JVXS12P9076P6f7",

('romantic','english','90s'):"https://open.spotify.com/playlist/1eYbWPjLa9JBfMgfTMaxMJ",
('romantic','english','early20s'):"https://open.spotify.com/playlist/1ZDgrHCim8hCsDUoPfCEbY",
('romantic','english','late20s'):"https://open.spotify.com/playlist/6BI8aUrXAxW0AqOBlr2b7h",

('party','english','90s'):"https://open.spotify.com/playlist/3IMOBPC3NqlYWyoKNgSluB",
('party','english','early20s'):"https://open.spotify.com/playlist/5uk9YatFuHNRQ4A5fJcnB4",
('party','english','late20s'):"https://open.spotify.com/playlist/7lJWhVTtuRkisRchiEdYXr"
}

# 🎧 Button
if st.button("🎧 Get Playlist 🎶"):
    result = playlists.get((mood, lang, gen))

    if result:
        st.markdown('<div class="playlist-card">', unsafe_allow_html=True)

        st.success(f"{mood_emoji[mood]} {lang_emoji[lang]} {gen_emoji[gen]} Perfect match!")

        st.markdown(f"### 🎶 Your {mood} playlist is ready!")
        st.markdown(f"[👉 Open Playlist]({result})")

        embed = result.replace("open.spotify.com", "open.spotify.com/embed")
        st.components.v1.iframe(embed, height=380)

        st.markdown("### 🎉 Enjoy your music! 🔊")
        st.markdown('</div>', unsafe_allow_html=True)

        st.balloons()

    else:
        st.error("❌ No playlist found 😕")