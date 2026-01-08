from ..Config.exts import db

class Element_variable(db.Model):
    __tablename__ = 'element_variable'
    id_element = db.Column(db.Integer, primary_key=True)
    id_employees = db.Column(db.Integer, db.ForeignKey('employees.id_employees'), nullable=False)
    date_debut = db.Column(db.Date, nullable=False)
    date_fin = db.Column(db.Date, nullable=False)
    raison = db.Column(db.String(100))
    status = db.Column(db.String(20), default='En attente')
    est_paye = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f"<Element_variable> {self.type_fichier}"

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def update(self, id_element, id_employees, date_debut, date_fin, raison, status, est_paye):
        self.id_element = id_element
        self.id_employees = id_employees
        self.date_debut = date_debut
        self.date_fin = date_fin
        self.raison = raison
        self.status = status
        self.est_paye = est_paye

        db.session.commit()