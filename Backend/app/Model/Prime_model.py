from ..Config.exts import db

class Prime(db.Model):
    __tablename__ = 'prime'
    id_prime = db.Column(db.Integer, primary_key=True)
    id_bulletin_paies = db.Column(db.Integer, db.ForeignKey('bulletin_paies.id_bulletin_paies'))
    description = db.Column(db.String(100))
    montant = db.Column(db.Float)

    def __repr__(self):
        return f"<Prime> {self.type_fichier}"
    
    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def update(self, id_prime, id_bulletin_paies, description, montant):
        self.id_prime = id_prime
        self.id_bulletin_paies = id_bulletin_paies
        self.description = description
        self.montant = montant

        db.session.commit() 