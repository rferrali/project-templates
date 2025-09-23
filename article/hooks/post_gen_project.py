import os
assets  = '<< cookiecutter.assets >>' == 'True'
bib  = '<< cookiecutter.bib >>' == 'True'
gitignore  = '<< cookiecutter.gitignore >>' == 'True'
if assets:
    os.makedirs("assets/tables")
    os.makedirs("assets/figures")
if not bib:
    os.remove("references.bib")
else: 
    os.makedirs("static")
if gitignore:
    os.rename(".gitignore.template", ".gitignore")
else:
    os.remove(".gitignore.template")