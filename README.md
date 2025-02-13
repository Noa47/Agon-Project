# Projet de Programmation

Ce dépôt contient trois répertoires importants:

- `<project_name>/`: Code source du projet.

- `reports/preliminary`: Code LaTeX du rapport préliminaire.
- `reports/final`: Code LaTeX du rapport final.

# Prerequisites

Have Python3 and pip3 installed

# First step 
Create virtual environment
- `python3 -m venv .venv`
- `source .venv/bin/activate`

Go to directory `/agon` and install dependancies by running the following command inside:

`pip install -e .`

NB : PyGObject has external dependancies, not handled by pip.
For the CLI it's not yet needed, so we are removing it from ./agon/pyproject.toml file

Eventually we will need it for the gui, will solve the dependency issues in a seperate branch 

https://www.labri.fr/perso/fleury/posts/programming/packaging-a-python-project-with-setuptools.html
