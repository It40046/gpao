from flask import request
from flask_restx import Namespace, Resource, fields
from ..Model.Employe_model import Employee
from ..Config.exts import db

Employee_ns = Namespace('Employee', description="Gestion des employés")

Employee_model = Employee_ns.model(
    "Employee",
    {
        "id_employees": fields.Integer(readOnly=True),
        "nom_employees": fields.String(required=True, description="Nom de famille"),
        "prenom_employees": fields.String(required=True, description="Prénom"),
        "email": fields.String(required=True, description="Email professionnel"),
        "telephone": fields.String(description="Numéro de téléphone"),
        "adresse": fields.String(description="Adresse complète"),
        "numero_carte_bancaire": fields.String(required=True, description="IBAN ou Numéro de compte"),
        "numero_carte_social": fields.String(description="Numéro de sécurité sociale"),
        "id_department": fields.Integer(required=True, description="ID du département lié"),
    },
)

@Employee_ns.route("/")
class EmployeeList(Resource):
    @Employee_ns.marshal_list_with(Employee_model)
    def get(self):
        all_employees = Employee.query.all()
        return all_employees

    @Employee_ns.marshal_with(Employee_model)
    @Employee_ns.expect(Employee_model)
    def post(self):
        data = request.get_json() or request.form

        new_employee = Employee(
            nom_employees=data.get('nom_employees'),
            prenom_employees=data.get('prenom_employees'),
            email=data.get('email'),
            telephone=data.get('telephone'),
            adresse=data.get('adresse'),
            numero_carte_bancaire=data.get('numero_carte_bancaire'),
            numero_carte_social=data.get('numero_carte_social'),
            id_department=data.get('id_department')
        )
        
        new_employee.save()
        
        return new_employee, 201

@Employee_ns.route('/<int:id>')
class EmployeeResource(Resource):
    @Employee_ns.marshal_with(Employee_model)
    def get(self, id):
        employee = Employee.query.get_or_404(id)
        return employee

    @Employee_ns.marshal_with(Employee_model)
    @Employee_ns.expect(Employee_model)
    def put(self, id):
        employee_update = Employee.query.get_or_404(id)
        data = request.get_json() or request.form
        employee_update.nom_employees = data.get('nom_employees', employee_update.nom_employees)
        employee_update.prenom_employees = data.get('prenom_employees', employee_update.prenom_employees)
        employee_update.email = data.get('email', employee_update.email)
        employee_update.telephone = data.get('telephone', employee_update.telephone)
        employee_update.adresse = data.get('adresse', employee_update.adresse)
        employee_update.numero_carte_bancaire = data.get('numero_carte_bancaire', employee_update.numero_carte_bancaire)
        employee_update.numero_carte_social = data.get('numero_carte_social', employee_update.numero_carte_social)
        employee_update.id_department = data.get('id_department', employee_update.id_department)

        db.session.commit()
        return employee_update

    @Employee_ns.marshal_with(Employee_model)
    def delete(self, id):
        employee_delete = Employee.query.get_or_404(id)
        employee_delete.delete()
        return employee_delete, 200

@Employee_ns.route('/departement/<int:id_department>')
class EmployeeByDepartment(Resource):
    @Employee_ns.marshal_list_with(Employee_model)
    def get(self, id_department):
        employees = Employee.query.filter_by(id_department=id_department).all()
        return employees