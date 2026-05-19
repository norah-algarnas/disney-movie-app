import streamlit as st
import pandas as pd

# Disney background
st.markdown("""
<style>
.stApp{
background-image:url("https://wallpapercave.com/wp/wp4996410.jpg");
background-size:cover;
background-position:center;
background-attachment:fixed;
}

[data-testid="stHeader"]{
background:rgba(0,0,0,0);
}

[data-testid="stAppViewContainer"]{
background-color:rgba(255,255,255,0.75);
}
</style>
""", unsafe_allow_html=True)


st.title("✨ Disney Movie Recommendation App ✨")

movie = st.text_input(
    "Enter your favorite Disney movie"
)

rating = st.slider(
    "Rate this movie ⭐",
    1,
    10,
    5
)

genre = st.radio(
    "Choose category",
    ["Adventure", "Comedy", "Fantasy", "Animation"]
)

if st.checkbox("Show Disney recommendation 🎬"):
    st.write("Recommended movie: Frozen ❄️")

data = pd.DataFrame({
    "Disney Movie": [
        "Frozen",
        "Moana",
        "Tangled",
        "The Lion King"
    ],

    "Rating":[9,8,9,10]
})

st.dataframe(data)

if st.button("Submit 💖"):
    st.success("Disney preferences saved! 🎉")
    st.balloons()