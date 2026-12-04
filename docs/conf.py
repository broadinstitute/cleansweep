"""Sphinx configuration for the CleanSweep documentation."""
from cleansweep.__version__ import __version__

project = "CleanSweep"
author = "Marco Teixeira"
copyright = "2024, Marco Teixeira"
release = __version__
version = __version__

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

# Docstrings follow the NumPy style
napoleon_google_docstring = False
napoleon_numpy_docstring = True

# `name` in docstrings links to the Python object with that name
default_role = "py:obj"

autodoc_member_order = "bysource"
autodoc_typehints = "description"

html_theme = "shibuya"
html_title = f"CleanSweep {__version__}"
# Address of the published site. Shibuya's "Copy page" and "Open in ..."
# buttons read each page's source from <html_baseurl>/_sources/
html_baseurl = "https://broadinstitute.github.io/cleansweep/"
html_theme_options = {
    "github_url": "https://github.com/broadinstitute/cleansweep",
}
# Repository for the "Edit this page" links and the GitHub box in the sidebar
html_context = {
    "source_type": "github",
    "source_user": "broadinstitute",
    "source_repo": "cleansweep",
    "source_version": "main",
    "source_docs_path": "/docs/",
}
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]
