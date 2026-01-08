from ..Config.exts import db
from datetime import datetime

class Bulletin_paies(db.Model):
    __tablename__ = 'bulletin_paies'
    id_bulletin_paies = db.Column(db.Integer, primary_key=True)
    id_employees = db.Column(db.Integer, db.ForeignKey('employees.id_employees'), nullable=False)
    mois = db.Column(db.String(20), nullable=False)
    date_paiement = db.Column(db.Date, default=datetime.utcnow)
    salaire_de_base = db.Column(db.Float, nullable=False)
    salaire_a_paie = db.Column(db.Float, nullable=False)
    salaire_net = db.Column(db.Float, nullable=False)
    details = db.Column(db.Text)

    def __repr__(self):
        return f"<Bulletin_paies> {self.type_fichier}"
    
    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def update(self, id_bulletin_paies, id_employees, mois, date_paiement, salaire_de_base, salaire_a_paie, salaire_net, details):
        self.id_bulletin_paies = id_bulletin_paies
        self.id_employees = id_employees
        self.mois = mois
        self.date_paiement = date_paiement
        self.salaire_de_base = salaire_de_base
        self.salaire_a_paie = salaire_a_paie
        self.salaire_net = salaire_net
        self.details = details

        db.session.commit() 