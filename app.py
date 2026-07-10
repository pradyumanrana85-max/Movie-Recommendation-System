import streamlit as st
import pickle
import requests
import time
import os
import gdown

FILE_ID = "11jPw1HV7PysCcOUbsmUdo4zLgREnbOdY"
OUTPUT = "models/similarity.pkl"

if not os.path.exists(OUTPUT):
    st.info("⬇️ Downloading AI model for the first time. Please wait...")
    url = f"https://drive.google.com/uc?id={FILE_ID}"
    gdown.download(url, OUTPUT, quiet=False)

API_KEY = "2468a599e5f754e7422aa69b09991fd9"

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)

st.markdown("""
<style>

.block-container{
    padding-top:2rem;
}

</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>

.main{
    background-color:#0E1117;
}

.stButton>button{
    width:100%;
    height:50px;
    border-radius:10px;
    font-size:18px;
    font-weight:bold;
}

.stSelectbox label{
    font-size:18px;
    font-weight:bold;
}

footer{
    visibility:hidden;
}

</style>
""", unsafe_allow_html=True)



movies = pickle.load(open("models/movies.pkl", "rb"))
similarity = pickle.load(open("models/similarity.pkl", "rb"))

movie_list = movies["title"].values


st.sidebar.title("🎬 Movie Recommender")

st.sidebar.info(f"📽️ {len(movie_list)} Movies Available")

st.sidebar.markdown("---")

st.sidebar.markdown("""
## 📖 About Project
                    


st.sidebar.info(
    "📧 pradyumanrana85@gmail.com\n\n💻 GitHub:\nhttps://github.com/pradyumanrana85-max"
)
This project recommends similar movies using Content Based Machine Learning.

### 👨‍💻 Developer
Pradyuman Rana

### 🛠 Technologies
- Python
- Pandas
- Scikit-Learn
- Streamlit
- Pickle
- Requests
- TMDB API *(Coming Soon)*

### 🚀 Features
✅ Recommend Similar Movies

✅ Fast Search

✅ Beautiful UI

✅ Machine Learning

✅ Future Poster Support

---
⭐ Version 1.0
""")

st.title("🍿 Movie Recommendation System")

st.write(
    "Find movies similar to your favourite movie using AI & Machine Learning."
)

st.markdown("### Select your favourite movie and click Recommend 🎥")

st.info(f"🎬 {len(movie_list)} Movies Available")



def fetch_poster(movie_id):

    API_KEY = "2468a599e5f754e7422aa69b09991fd9"

def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=15)

        if response.status_code != 200:
            return None

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path

        return None

    except requests.exceptions.RequestException as e:
        print("TMDB Error:", e)
        return None


def recommend(movie):

    movie_index = movies[movies["title"] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []
    recommended_posters = []

    for i in movies_list:

        movie_id = movies.iloc[i[0]].movie_id

        recommended_movies.append(
            movies.iloc[i[0]].title
        )

        print(movie_id)
        recommended_posters.append(fetch_poster(movie_id))

        
    return recommended_movies, recommended_posters




selected_movie = st.selectbox(
    "🔍 Search Movie",
    movie_list
)



if st.button("🎥 Recommend Movies"):
    with st.spinner("Finding similar movies... 🍿"):
     time.sleep(1.5)
     recommendations, posters = recommend(selected_movie)

    

    st.success("Top 5 Recommended Movies 🎉")

    st.toast("Recommendations Ready! 🍿")

    cols = st.columns(5)

    for i in range(5):

        with cols[i]:

            if posters[i]:

                st.image(
                    posters[i],
                    use_container_width=True
                )

            else:

             st.image(
    "assets/movie_placeholder.png",
    use_container_width=True
)

            st.markdown(
                f"<center><b>{recommendations[i]}</b></center>",
                unsafe_allow_html=True
            )



st.markdown("---")

st.markdown("""
---
<center>

<h2>🎬 Movie Recommendation System</h2>

Made by <b>Pradyuman Rana</b>

Python • Machine Learning • Streamlit • TMDB API

© 2026 All Rights Reserved

</center>
""", unsafe_allow_html=True)