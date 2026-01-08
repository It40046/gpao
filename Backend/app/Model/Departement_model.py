from ..Config.exts import db

class Departement(db.Model):
    __tablename__ = 'departement'
    id_departement = db.Column(db.Integer, primary_key=True)
    nom_departement = db.Column(db.String(100), nullable=False, unique=True)
    employees = db.relationship('Employee', backref='department', lazy=True)

    def __repr__(self):
        return f"<Departement> {self.type_fichier}"
    
    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def update(self, id_departement, nom_departement):
        self.id_departement = id_departement
        self.nom_departement = nom_departement
        db.session.commit() 