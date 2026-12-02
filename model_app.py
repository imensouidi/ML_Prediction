import streamlit as st
import joblib
import numpy as np

# Chargement du modèle sauvegardé
model = joblib.load("regression.joblib")

st.title("Estimation du prix d'une maison")

# Champs du formulaire
taille = st.number_input("Taille (m²)", min_value=0.0, value=100.0, step=1.0)
chambres = st.number_input("Nombre de chambres", min_value=0, value=3, step=1)
jardin = st.number_input("Présence d'un jardin (1 = oui, 0 = non)",
                         min_value=0, max_value=1, value=0, step=1)

# Au clic, on envoie les données au modèle
if st.button("Prédire"):
    X = np.array([[taille, chambres, jardin]])
    prediction = model.predict(X)
    st.write(f"Prix estimé : {prediction[0]:,.0f} €")