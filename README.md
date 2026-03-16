# 🏠 Prédiction des prix immobiliers en Californie

##  Description

Ce projet est une analyse complète du dataset California Housing. 
L'objectif est de prédire le prix médian des logements d'un district 
californien à partir de ses caractéristiques géographiques, 
démographiques et économiques.

Ce projet couvre l'ensemble du cycle d'un projet data science :
exploration des données, preprocessing, modélisation et évaluation.

##  Structure du projet
```
california-housing/
├── data/
│   ├── raw/                  # Données brutes originales
│   └── processed/            # Données préparées pour la modélisation
├── notebooks/
│   ├── 01_exploration.ipynb  # Analyse exploratoire des données
│   ├── 02_preprocessing.ipynb # Nettoyage et préparation des données
│   └── 03_modeling.ipynb     # Modélisation et évaluation
├── reports/
│   └── figures/              # Graphiques et visualisations
├── src/
│   ├── __init__.py
│   └── data_loader.py        # Module de chargement des données
├── requirements.txt
└── README.md
```

##  Dataset

- **Source** : California Housing Dataset (Aurélien Géron)
- **Taille** : 20 640 districts californiens
- **Variables** : 10 variables (9 numériques, 1 catégorielle)
- **Cible** : median_house_value — valeur médiane des logements en $

##  Étapes du projet

### 1. Exploration des données
- Analyse des distributions de chaque variable
- Détection des valeurs manquantes
- Carte interactive des prix par localisation géographique
- Matrice de corrélation entre les variables

### 2. Preprocessing
- Imputation des valeurs manquantes par la médiane
- Feature engineering : création de 3 nouvelles variables
- Encodage One-Hot de la variable catégorielle ocean_proximity
- Normalisation des variables numériques

### 3. Modélisation
Trois modèles ont été entraînés et comparés :

| Modèle | RMSE | R² |
|---|---|---|
| Régression Linéaire | 72 701 $ | 0.5967 |
| Random Forest | 50 325 $ | 0.8067 |
| **Gradient Boosting** | **48 866 $** | **0.8178** |

Le Gradient Boosting est le modèle retenu avec un R² de 0.82 
et une erreur moyenne de 48 866 $.

##  Résultats clés

- Le **revenu médian** est la variable la plus prédictive 
  du prix des logements avec une importance de 52%.
- La **proximité à l'océan** est le deuxième facteur 
  le plus important avec 15% d'importance.
- Le **feature engineering** a apporté une valeur réelle : 
  population_per_household est la 3ème variable la plus 
  importante avec 12% d'importance.
- Le Gradient Boosting réduit l'erreur de **33%** 
  par rapport à la régression linéaire de base.

##  Technologies utilisées

- **Python 3**
- **Pandas** — manipulation des données
- **NumPy** — calculs numériques
- **Matplotlib / Seaborn** — visualisations statiques
- **Folium** — carte interactive
- **Scikit-learn** — modèles de machine learning

##  Installation
```bash
# Cloner le projet
git clone https://github.com/ton-username/california-housing.git
cd california-housing

# Créer et activer l'environnement virtuel
python -m venv venv
venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt

# Lancer Jupyter
jupyter notebook
```

##  Auteur

AFODJI Abdul Andil Toyin — [LinkedIn] — 
[GitHub](https://github.com/Oluwatoyinandil)