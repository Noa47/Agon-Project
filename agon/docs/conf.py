# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information
import sys
from pathlib import Path

sys.path.insert(0, str(Path('..').resolve()))

project = 'agon-1'
copyright = '2025, PARIS Noa, MOLZA Jeremy, LY Duc Huy, CAPEL Maxime, KADIONIK Sacha'
author = 'PARIS Noa, MOLZA Jeremy, LY Duc Huy, CAPEL Maxime, KADIONIK Sacha'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx_rtd_theme',
    'sphinx.ext.autodoc',
    ]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'classic'
html_theme_options = {
    "sidebarwidth" : 300,
    "stickysidebar" : True,
    "body_min_width" : "100%",
}
html_static_path = ['_static']
