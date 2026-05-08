# TaxCollector - Système de Suivi des Recettes Fiscales

## Description

TaxCollector est une application web développée avec Django et Bootstrap permettant à une administration fiscale de recenser les paiements des impôts, de suivre les contributions par type de taxe et d'assurer une traçabilité rigoureuse des entrées de fonds publics.

## Fonctionnalités

### Principales
- **Enregistrement des recettes** : Saisie de chaque versement avec identification du contribuable
- **Classification fiscale** : Précision du type d'impôt (IR, TVA, Taxe foncière, IS)
- **Gestion temporelle** : Suivi des dates de paiement pour identifier les périodes de forte collecte
- **Recherche et filtrage** : Recherche par nom de contribuable, filtrage par type d'impôt, montant et date

### Interface utilisateur
- **Tableau de bord** : Vue d'ensemble avec statistiques et indicateurs clés
- **Interface d'administration** : Interface Django `/admin` configurée pour la gestion complète
- **Design Bootstrap** : Interface moderne et professionnelle avec badges et tableaux récapitulatifs

### Types d'utilisateurs
- **Agent du Trésor (Admin)** : Accès complet à l'administration et aux rapports
- **Analyste Fiscal** : Accès à la consultation et l'enregistrement des recettes

## Architecture

### Modèles de données
- **Contribuable** : Registre des personnes soumises à l'impôt
- **TypeImpot** : Référentiel des différentes taxes existantes
- **Recette** : Détails du flux financier perçu

### Structure du projet
```
TaxCollector/
├── manage.py
├── requirements.txt
├── README.md
├── TaxCollector/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── fiscal/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── templatetags/
│       ├── __init__.py
│       └── fiscal_filters.py
├── templates/
│   ├── base.html
│   └── fiscal/
│       ├── dashboard.html
│       ├── liste_recettes.html
│       ├── ajouter_recette.html
│       ├── modifier_recette.html
│       ├── supprimer_recette.html
│       └── detail_contribuable.html
└── static/
    └── css/
```

## Installation

### Prérequis
- Python 3.8+
- pip

### Étapes d'installation

1. **Cloner le projet**
   ```bash
   git clone <repository-url>
   cd TaxCollector
   ```

2. **Créer un environnement virtuel**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows: venv\Scripts\activate
   ```

3. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer la base de données**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Créer un superutilisateur**
   ```bash
   python manage.py createsuperuser
   ```

6. **Démarrer le serveur de développement**
   ```bash
   python manage.py runserver
   ```

7. **Accéder à l'application**
   - Interface principale : http://127.0.0.1:8000/
   - Administration : http://127.0.0.1:8000/admin/

## Configuration initiale

### Création des types d'impôts
1. Accéder à l'administration : `/admin/`
2. Aller dans "Types d'impôt"
3. Ajouter les types d'impôts nécessaires :
   - Impôt sur le revenu
   - TVA
   - Taxe foncière
   - Impôt sur les sociétés

### Création des contribuables
1. Dans l'administration, aller dans "Contribuables"
2. Ajouter les contribuables (particuliers ou entreprises)

## Utilisation

### Enregistrement d'une recette
1. Depuis le tableau de bord, cliquer sur "Ajouter une recette"
2. Sélectionner le contribuable et le type d'impôt
3. Saisir le montant et la date de paiement
4. Ajouter une référence et observations si nécessaire

### Recherche et filtrage
1. Accéder à la liste des recettes
2. Utiliser le formulaire de recherche pour :
   - Rechercher par nom ou identifiant fiscal
   - Filtrer par type d'impôt
   - Filtrer par montant (min/max)
   - Filtrer par période

### Consultation des statistiques
- Le tableau de bord affiche :
  - Total des recettes
  - Nombre de versements
  - Répartition par type d'impôt
  - Top contribuables
  - Recettes récentes

## Développement

### Personnalisation
- Modifier `fiscal/models.py` pour adapter les modèles
- Personnaliser les templates dans `templates/fiscal/`
- Adapter les styles CSS dans `static/css/`

### Déploiement
Pour la production :
1. Modifier `DEBUG = False` dans `settings.py`
2. Configurer `ALLOWED_HOSTS`
3. Utiliser un serveur WSGI (Gunicorn, uWSGI)
4. Configurer une base de données PostgreSQL si nécessaire

## Licence

Ce projet est développé dans le cadre d'un examen pratique Django.

## Support

Pour toute question ou problème, contacter l'administrateur système.
