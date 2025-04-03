# Projet de Programmation

Ce dépôt contient trois répertoires importants:

- `./agon-1/agon`: Code source du projet.

- `./reports/preliminary`: Code LaTeX du rapport préliminaire.
- `./reports/final`: Code LaTeX du rapport final.

# Agon-1 🚀

[![Python Version](https://img.shields.io/badge/Python-3.12%2B-yellow)](https://python.org)
[![Pytest Version](https://img.shields.io/badge/Pytest-8.3%2B-green)](https://docs.pytest.org/en/stable/)
[![Sphinx Version](https://img.shields.io/badge/Sphinx-4.0%2B-blue)](https://www.sphinx-doc.org/en/master/)
[![PyGobject Version](https://img.shields.io/badge/PyGobject-3.38%2B-white)](https://pygobject.readthedocs.io/en/latest/)
[![License](https://img.shields.io/badge/License-BSD--2--Clause-lightgrey)](https://opensource.org/licenses/BSD-2-Clause)

Agon est un jeu de stratégie au tour par tour pour deux joueurs, où chaque joueur doit amener sa reine au centre d'un plateau de 11x11 cases, entourée de ses six gardes.

## Fonctionnalités ✨

- Liste des fonctionnalités principales
    - Mode solo contre l'IA
    - Mode multijoueur local
    - Sauvegarde et chargement de parties

## Table des matières 📚

- [Installation](#installation-)
- [Documentation](#documentation-)
- [Utilisation](#utilisation-)
- [Tests](#tests-)
- [Auteurs](#auteurs-)

## Installation ⚙️

### Prérequis

- Python 3.12+
- pip ou pip3
- Dépendances externes pour assurer que `pip` puisse intaller PyGObject: lancer la commande suivante :

```
sudo apt install libgirepository-2.0-dev gcc libcairo2-dev pkg-config python3-dev gir1.2-gtk-4.0 
```

Si besoin, se référer au [guide d'installation de PyGObject](https://pygobject.gnome.org/getting_started.html).

### Instructions

1. Cloner le dépôt :
```bash
git clone https://gitlab.emi.u-bordeaux.fr/pdp-2025/agon-1.git
cd agon-1
```

2. Créer un environnement virtuel (recommandé) :
```bash
python -m venv .venv
source .venv/bin/activate  # Sur Linux/MacOS
```

3. Installer les dépendances :
```bash
cd agon/
pip install -e .
```


## Documentation 📖

Pour générer la documentation, exécutez la commande suivante à partir du répertoire `agon` :
```bash
cd docs/
make html
```

La documentation sera générée dans le répertoire `_build/html/`.

## Utilisation 🖥️

Lancer le projet : 
```bash
agon -[options] # faites -h ou --help pour afficher les options de lancements
```

Options de lancement du jeu 

Options de ligne de commande pendant la boucle de jeu
``` 
-s  : sauvegarder le jeu dans un fichier situé dans agon/agon_project/saves
-q  : quitter le programme
-rs : recommencer la partie
-u  : undo, retourner au coup précédent
-r  : redo, dépiler les coups des commandes undo
```

## Tests 🧪

Exécuter les tests unitaires
```bash
pytest tests/
```

## Licence 📜

Ce projet est sous licence BSD-2-Clause. Voir le fichier [LICENSE](agon/LICENCE.md) pour plus d'informations.

## Auteurs 👥

- [Duc Huy LY]()
- [Maxime CAPEL]()
- [Jeremy MOLZA]()
- [Sacha KADIONIK]()
- [Noa PARIS]()

## Sources 📦

```bash
# A compléter
```
