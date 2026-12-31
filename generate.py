from pathlib import Path
import json
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

base_dir = Path(__file__).resolve().parent

# Charger les variables générales YAML
with open(base_dir / "variables.yml", encoding="utf-8") as file:
    variables_yaml = yaml.safe_load(file)

# Charger les paramètres de génération JSON
with open(base_dir / "vars" / "config.json", encoding="utf-8") as file:
    variables_json = json.load(file)

# Fusionner les deux sources
variables = {**variables_yaml, **variables_json}

env = Environment(
    loader=FileSystemLoader(base_dir / "templates"),
    undefined=StrictUndefined,
    autoescape=False
)

output_dir = base_dir / "output"
output_dir.mkdir(exist_ok=True)

modeles = {
    "install_one.yml.j2": "install_one.yml",
    "install_multiple.yml.j2": "install_multiple.yml",
    "playbook.yml.j2": "playbook.yml"
}

for modele, fichier in modeles.items():
    template = env.get_template(modele)
    contenu = template.render(**variables)

    yaml.safe_load(contenu)

    destination = output_dir / fichier
    destination.write_text(contenu, encoding="utf-8")

    print(f"Playbook généré : {destination}")

print("Génération terminée avec succès.")
