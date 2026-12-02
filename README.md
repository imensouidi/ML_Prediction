# Prédiction du prix des maisons — API FastAPI, Docker et CI/CD

Projet de mise en production d'un modèle de machine learning de régression (prix de maisons) : entraînement, service web FastAPI, conteneurisation Docker, déploiement sur une VM et pipeline CI/CD avec GitHub Actions.

## Structure du projet

```
ML/
├── train_model.py          # Entraîne le modèle et génère regression.joblib
├── houses.csv              # Données d'entraînement
├── regression.joblib       # Modèle entraîné (généré par train_model.py)
├── main.py                 # API FastAPI (endpoint POST /predict)
├── model_app.py            # Interface Streamlit (exercice préliminaire)
├── test_client.py          # Client Python (bibliothèque requests) pour tester l'API
├── requirements.txt        # Dépendances Python
├── Dockerfile              # Image Docker du service
├── .gitignore
└── .github/workflows/
    ├── ci.yml              # CI : build et push de l'image sur Docker Hub
    └── cd.yml              # CD : déploiement sur la VM
```

## Prérequis

- Python 3.12 (la VM utilise Python 3.12)
- Docker Desktop (en local)
- Un compte Docker Hub et un compte GitHub

## Étape 1 — Entraîner le modèle

```bash
python train_model.py
```

Génère le fichier `regression.joblib`. Le modèle prend trois variables, dans cet ordre : `taille`, `chambres`, `jardin`.

## Étape 2 — Lancer l'API en local

Créer et activer un environnement virtuel :

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

Lancer le serveur :

```bash
uvicorn main:app --reload
```

L'API est accessible sur `http://127.0.0.1:8000`. La documentation interactive est disponible sur `http://127.0.0.1:8000/docs`.

### Endpoint `/predict`

- Méthode : `POST`
- Corps de la requête (JSON) :
  ```json
  {"taille": 120, "chambres": 3, "jardin": 1}
  ```
- Réponse :
  ```json
  {"y_pred": 289962.49}
  ```

Test avec le client Python :

```bash
python test_client.py
```

## Étape 3 — Conteneuriser avec Docker

Construire l'image :

```bash
docker build -t prediction-maison .
```

Lancer le conteneur (le port 8001 de la machine est relié au port 8000 du conteneur) :

```bash
docker run -d --name prediction -p 8001:8000 --restart unless-stopped prediction-maison
```

Tester :

```bash
curl -X POST http://127.0.0.1:8001/predict \
  -H "Content-Type: application/json" \
  -d '{"taille": 120, "chambres": 3, "jardin": 1}'
```

## Étape 4 — Déployer sur une VM

Sur la VM (`<IP_VM>`) :

1. Copier le Dockerfile, le code et le modèle dans un dossier personnel (`~/<initiales>`).
2. Installer Docker si nécessaire.
3. Construire et lancer le conteneur, comme en local, avec un port libre (ici `8001`).

Le service est alors accessible à `http://<IP_VM>:8001/docs`.

## Étape 5 — Pipeline CI/CD

### CI (`.github/workflows/ci.yml`)

À chaque push sur la branche `main` :
- connexion à Docker Hub,
- construction de l'image Docker à partir du Dockerfile,
- publication de l'image `<DOCKERHUB_USERNAME>/prediction-maison:latest` sur Docker Hub.

### CD (`.github/workflows/cd.yml`)

Déclenchée automatiquement quand la CI réussit :
- connexion SSH à la VM avec une clé dédiée,
- téléchargement de la nouvelle image (`docker pull`),
- remplacement du conteneur en cours d'exécution.

### Secrets GitHub à configurer

Dans *Settings → Secrets and variables → Actions* du dépôt :

| Nom | Contenu |
|---|---|
| `DOCKERHUB_USERNAME` | imensouidi |
| `DOCKERHUB_TOKEN` | Token d'accès Docker Hub (lecture/écriture) |
| `VM_HOST` | 20.19.81.140 |
| `VM_USER` | Utilisateur SSH sur la VM |
| `VM_SSH_KEY` | Contenu de la clé privée SSH (fichier `deploy_key`) |

Aucun secret ne doit apparaître dans les fichiers du dépôt. La clé publique correspondante (`deploy_key.pub`) est ajoutée à `~/.ssh/authorized_keys` sur la VM.

## Mettre à jour le modèle

1. Modifier le code ou le modèle.
2. Commit et push sur `main` :
   ```bash
   git add .
   git commit -m "Description de la modification"
   git push
   ```
3. La CI reconstruit l'image, puis la CD met à jour la VM automatiquement.
4. Vérifier dans l'onglet *Actions* du dépôt, puis sur `http://<IP_VM>:8001/docs`.

## Fichiers à ne jamais versionner

Le fichier `.gitignore` exclut notamment :
- `venv/` et `__pycache__/`,
- les clés SSH (`deploy_key`, `deploy_key.pub`),
- les fichiers de logs.

## Auteur

Imen Souidi — projet réalisé dans le cadre du mini-projet MLOps.
