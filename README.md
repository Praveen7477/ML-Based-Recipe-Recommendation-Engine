# ML-Based-Recipe-Recommendation-Engine

An end-to-end Machine Learning recommendation system that suggests recipes based on recipe similarity and user preferences using multiple recommendation techniques.

The project implements and compares:

* Content-Based Filtering
* Collaborative Filtering
* Matrix Factorization (SVD)

The final recommender system is deployed as an interactive Streamlit web application.

---

# 📌 Project Overview

Recommendation systems are widely used in platforms like Netflix, Amazon, and Spotify to personalize user experience.

In this project, recipe recommendations are generated using Food.com recipe and review datasets by analyzing:

* Recipe metadata
* User interactions
* Rating patterns
* Textual similarity

The system predicts and recommends recipes users are likely to enjoy.

---

# 🚀 Features

✅ Content-Based Recommendation System
✅ Collaborative Filtering Model
✅ Matrix Factorization using SVD
✅ TF-IDF Vectorization
✅ Cosine Similarity
✅ Hyperparameter Tuning
✅ RMSE & MAE Evaluation
✅ Streamlit Deployment
✅ Real-Time Recipe Recommendations

---

# 🧠 Recommendation Approaches

## 1. Content-Based Filtering

Uses:

* Ingredients
* Tags
* Recipe descriptions

TF-IDF vectorization converts recipe text into numerical vectors, and cosine similarity identifies similar recipes.

Example:
If a user selects:

* Spicy Chicken Pasta

The system may recommend:

* Creamy Chicken Pasta
* Cajun Chicken Pasta

---

## 2. Collaborative Filtering

Uses user interaction patterns and rating behavior to identify similar users/items and generate recommendations.

---

## 3. Matrix Factorization (SVD)

Uses latent factor decomposition to learn hidden user preferences and recipe characteristics from sparse interaction matrices.

This model achieved the best performance in the project.

---

# 📊 Evaluation Metrics

The models were evaluated using:

* RMSE (Root Mean Squared Error)
* MAE (Mean Absolute Error)

SVD achieved the lowest prediction error among all approaches.

---

# 🛠️ Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* NLP (TF-IDF)
* Cosine Similarity
* SVD / Matrix Factorization

---

# 🏗️ System Architecture

(Add your architecture diagram here)

---

# 💻 Streamlit Dashboard

(Add your dashboard screenshot here)

The Streamlit application allows users to:

* Select a recipe
* Generate top-N recommendations
* View real-time personalized suggestions

---

# 📂 Project Structure

```bash
Recipe-Recommendation-System/
│
├── app.py
├── recommendation_systems.ipynb
├── requirements.txt
├── README.md
├── tfidf.pkl
├── cosine_sim.pkl
├── recipes.pkl
│

```

---

# ▶️ Run the Project

## Clone repository

```bash
git clone <your-github-link>
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Run Streamlit app

```bash
streamlit run app.py
```

---

# 📈 Key Concepts Learned

* Recommendation Systems
* NLP & TF-IDF
* Cosine Similarity
* Collaborative Filtering
* Matrix Factorization
* Sparse Matrices
* Hyperparameter Tuning
* Model Evaluation
* ML Deployment

---

# 🔮 Future Improvements

* Hybrid Recommendation System
* Neural Collaborative Filtering
* Transformer-based recipe embeddings
* Personalized ranking
* Cloud deployment

---

# 👨‍💻 Author

Praveen
