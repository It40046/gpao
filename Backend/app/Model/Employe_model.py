from ..Config.exts import db

class Employee(db.Model):
    __tablename__ = 'employees'
    id_employees = db.Column(db.Integer, primary_key=True)
    nom_employees = db.Column(db.String(50), nullable=False)
    prenom_employees = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    telephone = db.Column(db.String(20))
    adresse = db.Column(db.String(200))
    numero_carte_bancaire = db.Column(db.String(50), nullable=False) 
    numero_carte_social = db.Column(db.String(50), unique=True) 
    id_department = db.Column(db.Integer, db.ForeignKey('departments.id_departement'))
    contrat = db.relationship('Contrat', backref='employee', lazy=True)
    Bulletin_paies = db.relationship('Bulletin_paies', backref='employee', lazy=True)
    element_variable = db.relationship('Element_variable', backref='employee', lazy=True)

    def __repr__(self):
        return f"<Employee> {self.type_fichier}"
    
    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def update(self, id_employees, nom_employees, prenom_employees, email, telephone, adresse, numero_carte_bancaire, numero_cate_social):
        self.id_employees = id_employees
        self.nom_employees = nom_employees
        self.prenom_employees = prenom_employees
        self.email = email
        self.telephone = telephone
        self.adresse = adresse
        numero_carte_bancaire = numero_carte_bancaire
        numero_cate_social = numero_cate_social

        db.session.commit()