import os
import sys

sys.path.insert(
    0, os.path.abspath("../../dnd_pipeline")
)  # adjust path relative to conf.py
sys.path.insert(0, os.path.abspath("../.."))  # adjust path relative to conf.py


# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "DnD Pipeline"
copyright = "2025, Ricardo Santiago Araujo"
author = "Ricardo Santiago Araujo"
release = "1"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ["sphinx.ext.autodoc"]

templates_path = ["_templates"]
exclude_patterns = []


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "alabaster"
html_static_path = ["_static"]
