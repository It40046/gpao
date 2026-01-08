from ..Config.exts import db

class Contrat(db.Model):
    __tablename__ = 'contrat'
    id_contrat = db.Column(db.Integer, primary_key=True)
    id_employees = db.Column(db.Integer, db.ForeignKey('employees.id_employees'), nullable=False)
    date_debut = db.Column(db.Date, nullable=False)
    date_fin = db.Column(db.Date, nullable=True)
    type_contrat = db.Column(db.String(20), nullable=False)
    salaire_base = db.Column(db.Float, nullable=False)
    heure_sup = db.Column(db.Float)
    actif = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f"<Contrat> {self.type_fichier}"
    
    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def update(self, id_contrat, id_employees, date_debut, date_fin, type_contrat, salaire_base, heure_sup, actif):
        self.id_contrat = id_contrat
        self.id_employees = id_employees
        self.date_debut = date_debut
        self.date_fin = date_fin
        self.type_contrat = type_contrat
        self.salaire_base = salaire_base
        self.heure_sup = heure_sup
        self.actif = actif

        db.session.commit()