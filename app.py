import streamlit as st
import pandas as pd
import pickle

# Load saved files
tfidf = pickle.load(open('tfidf.pkl', 'rb'))

cosine_sim = pickle.load(open('cosine_sim.pkl', 'rb'))

df = pd.read_pickle('recipes.pkl')

# Recommendation function
def recommend(recipe_name):

    idx = df[df['name'] == recipe_name].index[0]

    similarity_scores = list(enumerate(cosine_sim[idx]))

    similarity_scores = sorted(
        similarity_scores,
        key=lambda x: x[1],
        reverse=True
    )

    similarity_scores = similarity_scores[1:6]

    recipe_indices = [i[0] for i in similarity_scores]

    return df['name'].iloc[recipe_indices]


# Streamlit UI
st.title("Recipe Recommendation System")

recipe_input = st.selectbox(
    "Select a Recipe",
    df['name'].dropna().unique()
)

if st.button("Recommend"):

    recommendations = recommend(recipe_input)

    st.subheader("Recommended Recipes")

    for recipe in recommendations:
        st.write(recipe)
        