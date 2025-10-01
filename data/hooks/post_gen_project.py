import os
from cookiecutter.main import cookiecutter
import subprocess

# user variables
use_stata = '{{ cookiecutter.use_stata }}' == 'True'

# create directories
os.makedirs("assets/tables")
os.makedirs("assets/figures")
os.makedirs("bin/tex")
os.makedirs("bin/src/data")
os.makedirs("bin/src/analysis")
os.makedirs("data")
os.makedirs("tex")


# create devcontainer template
cookiecutter(
    'gh:rferrali/project-templates',
    output_dir=".",
    no_input=True,
    directory='./devcontainer',
    extra_context={
        'image_version': '{{ cookiecutter.image_version }}'
    }
)

# create latex templates
cookiecutter(
    'gh:rferrali/project-templates',
    output_dir="./tex",
    no_input=True,
    directory='./article',
    extra_context={
        'title': '{{ cookiecutter.project_name }}',
        'short_title': '{{ cookiecutter.project_name }}',
        'first_name': '{{ cookiecutter.first_name }}',
        'last_name': '{{ cookiecutter.last_name }}',
        'email': '{{ cookiecutter.email }}',
        'institution': '{{ cookiecutter.institution }}',
        'assets': False,
        'bib': False,
        'gitignore': False
    }
)

cookiecutter(
    'gh:rferrali/project-templates',
    output_dir="./tex",
    no_input=True,
    directory='./appendix',
    extra_context={
        'title': '{{ cookiecutter.project_name }}',
        'short_title': '{{ cookiecutter.project_name }}',
        'first_name': '{{ cookiecutter.first_name }}',
        'last_name': '{{ cookiecutter.last_name }}',
        'email': '{{ cookiecutter.email }}',
        'institution': '{{ cookiecutter.institution }}',
        'assets': False,
        'bib': False,
        'gitignore': False
    }
)

cookiecutter(
    'gh:rferrali/project-templates',
    output_dir="./tex",
    no_input=True,
    directory='./presentation',
    extra_context={
        'title': '{{ cookiecutter.project_name }}',
        'short_title': '{{ cookiecutter.project_name }}',
        'first_name': '{{ cookiecutter.first_name }}',
        'last_name': '{{ cookiecutter.last_name }}',
        'email': '{{ cookiecutter.email }}',
        'institution': '{{ cookiecutter.institution }}',
        'assets': False,
        'bib': False,
        'gitignore': False
    }
)

# Stata specific
if not use_stata:
    os.remove("./src/analysis/main.do")
    os.remove("./src/data/data.do")
    os.remove("./setup.do")

# Git specific
os.rename(".gitignore.template", ".gitignore")
subprocess.call(['git', 'init'])
subprocess.call(['git', 'add', '*'])
subprocess.call(['git', 'commit', '-m', 'Initial commit'])

print("✅ Done! Project created in ./{{- cookiecutter.__project_slug }}")
print("⚠️ Don't forget to")
if use_stata:
    print("- Customize your devcontainer.json file to set up paths to stata.lic")
print("- read the README.md file for additional setup instructions")
