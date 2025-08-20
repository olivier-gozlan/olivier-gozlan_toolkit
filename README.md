Voici un **README.md clair et complet** pour ton projet basé sur le code que tu as partagé :

---

# 🛠️ olivier\_gozlan\_toolkit

Un petit outil CLI en Python qui dit bonjour et utilise **Loguru** pour la journalisation (logging) avec une option `--name`.

---

## ✅ Fonctionnalités

* CLI simple basé sur **Click**
* Logging moderne avec **Loguru**
* Compatible **Poetry** et **pre-commit** (Ruff, formatage, etc.)

---

## 📂 Structure du projet

```
.
├── poetry.lock
├── pyproject.toml
├── README.md
├── src
│   └── olivier_gozlan_toolkit
│       ├── cli.py
│       └── __init__.py
└── tests
    └── __init__.py
```

---

## 🚀 Installation

1. **Cloner le dépôt**

   ```bash
   git clone https://github.com/<ton-utilisateur>/olivier_gozlan_toolkit.git
   cd olivier_gozlan_toolkit
   ```

2. **Installer les dépendances avec Poetry**

   ```bash
   poetry install
   ```

3. **Activer l'environnement virtuel**

   ```bash
   poetry shell
   ```

---

## ▶️ Utilisation du CLI

### **Exécuter la commande hello**

```bash
python src/olivier_gozlan_toolkit/cli.py --name Olivier
```

Ou si tu as configuré `pyproject.toml` avec :

```toml
[tool.poetry.scripts]
hello = "olivier_gozlan_toolkit.cli:hello"
```

Alors tu peux simplement faire :

```bash
poetry run hello --name Olivier
```

### **Exemple de sortie**

```
Hello Olivier!
2025-08-20 10:23:45.678 | INFO  | __main__:hello:21 - ✅ Hello executed.
```

---

## 📝 Code principal (extrait)

```python
from loguru import logger
import click

@click.command()
@click.option(
    "--name",
    help="The person to greet.",
)
def hello(name: str) -> None:
    """
    Say hello to NAME.
    """
    click.echo(f"Hello {name}!")
    logger.info("✅ Hello executed.")
```

---

## 🛡️ Qualité du code

### **Vérifier avec Ruff**

```bash
pre-commit run --all-files
```

### **Hooks installés**

* `check-yaml`, `check-toml`, `end-of-file-fixer`, `trailing-whitespace`
* `ruff-check` (analyse statique)
* (optionnel) `black`, `isort` pour le formatage

---

## ✅ Journalisation avec Loguru

* Niveau par défaut : `INFO`
* Personnalisable en ajoutant un sink :

```python
from loguru import logger
logger.remove()
logger.add("app.log", level="DEBUG", rotation="1 MB")
```
