from app import create_app, celery
from app.Config.exts import db
from flask.cli import with_appcontext
import click
from datetime import datetime, date
import json
from decimal import Decimal
from flask.json.provider import DefaultJSONProvider

class CustomJSONProvider(DefaultJSONProvider):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return float(obj)

        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
            
        return super().default(obj)

# Création de l'application via la factory
app = create_app()
app.json = CustomJSONProvider(app)

# Définition du shell context pour faciliter l'accès aux objets depuis le shell
@app.shell_context_processor
def make_shell_context():
    from app.Model.Employe_model import Employee
    from app.Model.Departement_model import Departement
    from app.Model.Contrat_model import Contrat
    from app.Model.Element_variable_model import Element_variable
    from app.Model.Prime_model import Prime
    from app.Model.Bulletin_paies_model import Bulletin_paies
    return {
        "db": db,
        "Employee": Employee,
        "Departement": Departement,
        "Contrat": Contrat,
        "Element_variable": Element_variable,
        "Prime": Prime,
        "Bulletin_paies": Bulletin_paies
    }

# Définition d'une commande CLI pour créer les tables si besoin
@click.command(name='create_tables')
@with_appcontext
def create_tables():
    db.create_all()

app.cli.add_command(create_tables)

# Création automatique des tables au démarrage de l'application
with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)