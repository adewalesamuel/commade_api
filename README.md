# commade_api - Documentation

## Description du projet

**commade_api** est une application backend de gestion de réservations construite avec **FastAPI**. Elle fournit une API complète pour gérer les réservations, les utilisateurs, les créneaux horaires et les administrateurs d'un système de réservation.

Les fonctionnalités principales incluent :
- Gestion des utilisateurs (inscription, connexion, profil)
- Gestion des créneaux horaires (slots)
- Système de réservations
- Interface d'administration pour gérer les utilisateurs et les créneaux
- Authentification sécurisée avec JWT
- Hachage de mots de passe avec bcrypt

## Technologies

- **FastAPI** : Framework API moderne et rapide pour Python
- **SQLAlchemy** : ORM pour la gestion de base de données
- **bcrypt** : Hachage des mots de passe (nécessite le compilateur Rust)
- **JWT (PyJWT)** : Authentification basée sur des tokens
- **SQLite / MySQL** : Base de données (configurable via `.env`)
- **Python 3.10+**

## Installation

### Prérequis

- **Python 3.10 ou supérieur**
- **Rust compiler** (requis pour installer bcrypt)

### Étapes d'installation

1. **Clonez le dépôt**
   ```bash
   git clone https://github.com/adewalesamuel/commade-api.git
   cd commade_api
   ```

2. **Installez Rust compiler** (nécessaire pour bcrypt) :
   ```bash
   # Via rustup (recommandé)
   curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
   
   # Ou via Homebrew sur macOS
   brew install rust
   ```

3. **Créez un environnement virtuel** :
   ```bash
   python -m venv venv
   source venv/bin/activate  # Sur Windows: venv\Scripts\activate
   ```

4. **Installez les dépendances Python** :
   ```bash
   pip install -r requirements.txt
   ```

5. **Configurez les variables d'environnement** :
   ```bash
   cp .env-exemple .env
   # Modifiez les valeurs dans .env selon vos besoins
   ```

6. **Initialisez la base de données** :
   ### Seed des données par défaut (admin)
    Pour peupler la base de données avec un administrateur par défaut, exécutez le script de seed depuis la racine du projet :
    ```bash
    # Depuis la racine du projet commade_api
    cd .. && python -m commade_api.database.seeders.admin_seed
    ```
    Cela créera un compte admin avec :
    - Username: admin
    - Email: admin@mail.com
    - Mot de passe: password (haché bcrypt)

 7. **Lancez l'application** :
   ```bash
   fastapi run
   ```

L'API sera accessible à `http://127.0.0.1:8000`

## Architecture

### Structure du projet

```
commade_api/
├── app/                    # Package principal de l'application
│   ├── main.py            # Point d'entrée FastAPI
│   ├── config.py          # Configuration depuis variables d'environnement
│   ├── db.py              # Initialisation de la base de données SQLAlchemy
│   ├── routes/            # Endpoints API
│   │   ├── auth.py        # Authentification (inscription, connexion)
│   │   ├── admin.py       # Routes administratives
│   │   ├── booking.py     # Gestion des réservations
│   │   └── slot.py        # Gestion des créneaux horaires
│   ├── core/              # Logique centrale
│   │   ├── auth/          # Entité et service d'authentification
│   │   ├── admin/         # Logique admin (entités, repository, service)
│   │   ├── booking/       # Logique réservation (entités, repository, service)
│   │   └── slot/          # Logique créneaux (entités, repository, service)
│   ├── models/            # Modèles de données SQLAlchemy
│   ├── schemas/           # Schémas Pydantic pour la validation
│   ├── libs/              # Bibliothèques utilitaires
│   │   ├── crypto.py      # Chiffrement/mot de passe (bcrypt)
│   │   ├── jwt.py         # Gestion des tokens JWT
│   │   └── abstraction.py # Interfaces abstraites
│   └── utils/             # Utilitaires divers
│       └── error.py       # Gestion des erreurs HTTP
├── database/               # Fichiers de base de données
│   ├── seeders/           # Données de seed
│   └── migrations/        # Migractions Alembic
├── api_docs/               # Documentation API générée
├── .env-exemple            # Exemple de configuration
├── requirements.txt        # Dépendances Python
└── README.md               # Cette documentation
```

### Flux de données

1. **Authentification** : Les utilisateurs s'inscrivent/connexion via `/auth`. Les mots de passe sont hachés avec bcrypt avant stockage.

2. **Gestion des créneaux (slots)** : Les administrateurs créent et gèrent les créneaux horaires via `/slot`. Les utilisateurs peuvent réserver des créneaux disponibles.

3. **Réservations** : Les utilisateurs effectuent des réservations via `/booking`. Le système vérifie la disponibilité des créneaux et crée les réservations.

4. **Administration** : L'interface `/admin` permet de gérer les utilisateurs, visualiser les réservations et configurer le système.