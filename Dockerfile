# Image de base : Python 3.12 léger (même version que la VM)
FROM python:3.12-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# Installer les dépendances (copié d'abord pour profiter du cache Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier le code et le modèle
COPY main.py regression.joblib ./

# Port sur lequel le service écoute dans le conteneur
EXPOSE 8000

# Commande lancée au démarrage du conteneur
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]