# Sphinx documentation configuration file for trosat-base

import os
import sys
import datetime

# Get version from setuptools_scm
try:
    from setuptools_scm import get_version
    version = get_version(root='..', relative_to=__file__)
    release = version
except ImportError:
    version = '0.0.0'
    release = '0.0.0'

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document) are in another directory,
# add these directories to sys.path here.
sys.path.insert(0, os.path.abspath('..'))

# -- Project information -----------------------------------------------------

project = 'trosat-base'
copyright = f'2012-{datetime.datetime.now().year}, Hartwig Deneke'
author = 'Hartwig Deneke'

# -- General configuration ---------------------------------------------------

extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
    'sphinx.ext.intersphinx',
    'sphinx.ext.autosummary',
]
autosummary_generate = True  # Generate autosummary stubs

# Napoleon settings
napoleon_google_docstring = False
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True

# Autodoc settings
autodoc_default_options = {
    'members': True,
    'member-order': 'bysource',
    'special-members': '__init__',
    'undoc-members': True,
    'show-inheritance': True,
}
autodoc_typehints = 'description'

# intersphinx mapping
intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'numpy': ('https://numpy.org/doc/stable/', None),
    'scipy': ('https://docs.scipy.org/doc/scipy/', None),
    'pandas': ('https://pandas.pydata.org/docs/', None),
    'xarray': ('https://xarray.pydata.org/en/stable/', None),
}

# templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------

html_theme = 'sphinx_rtd_theme'
html_theme_options = {
    'navigation_depth': 4,
    'collapse_navigation': False,
    'sticky_navigation': True,
}
html_static_path = ['_static']
# html_logo = '_static/logo.png'  # uncomment and add logo file to enable

# -- Options for HTMLHelp output ---------------------------------------------

htmlhelp_basename = 'trosat-basedoc'

# -- Options for LaTeX output ------------------------------------------------

latex_elements = {
    'papersize': 'a4paper',
    'pointsize': '11pt',
}

latex_documents = [
    ('index', 'trosat-base.tex', 'trosat-base Documentation',
     'Hartwig Deneke', 'manual'),
]

# -- Options for man pages ---------------------------------------------------

man_pages = [
    ('index', 'trosat-base', 'trosat-base Documentation',
     [author], 1)
]

# -- Options for Texinfo output ----------------------------------------------

texinfo_documents = [
    ('index', 'trosat-base', 'trosat-base Documentation',
     author, 'trosat-base', 'Base package of the TROPOS Satellite Tools',
     'Science/Research'),
]

# -- Options for Epub output -------------------------------------------------

epub_title = project
epub_author = author
epub_publisher = author
epub_copyright = copyright
epub_exclude_files = ['search.html']