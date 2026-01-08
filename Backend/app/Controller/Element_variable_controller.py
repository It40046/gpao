from flask import request
from flask_restx import Namespace, Resource, fields
from ..Model.Element_variable_model import Element_variable
from ..Config.exts import db

ElementVariable_ns = Namespace('ElementVariable', description="Gestion des éléments variables")

ElementVariable_model = ElementVariable_ns.model(
    "Element_variable",
    {
        "id_element": fields.Integer(readOnly=True),
        "id_employees": fields.Integer(required=True, description="ID de l'employé concerné"),
        "date_debut": fields.Date(required=True, description="Date de début (YYYY-MM-DD)"),
        "date_fin": fields.Date(required=True, description="Date de fin (YYYY-MM-DD)"),
        "raison": fields.String(description="Motif (ex: Maladie, Congé sans solde)"),
        "status": fields.String(description="Statut (En attente, Validé, Rejeté)", default='En attente'),
        "est_paye": fields.Boolean(description="Est-ce que cette période est rémunérée ?", default=True),
    },
)

@ElementVariable_ns.route("/")
class ElementVariableList(Resource):
    @ElementVariable_ns.marshal_list_with(ElementVariable_model)
    def get(self):
        all_elements = Element_variable.query.all()
        return all_elements

    @ElementVariable_ns.marshal_with(ElementVariable_model)
    @ElementVariable_ns.expect(ElementVariable_model)
    def post(self):
        data = request.get_json() or request.form

        new_element = Element_variable(
            id_employees=data.get('id_employees'),
            date_debut=data.get('date_debut'),
            date_fin=data.get('date_fin'),
            raison=data.get('raison'),
            status=data.get('status', 'En attente'), # Valeur par défaut si non fournie
            est_paye=data.get('est_paye', True)
        )
        
        new_element.save()
        return new_element, 201

@ElementVariable_ns.route('/<int:id>')
class ElementVariableResource(Resource):
    @ElementVariable_ns.marshal_with(ElementVariable_model)
    def get(self, id):
        element = Element_variable.query.get_or_404(id)
        return element

    @ElementVariable_ns.marshal_with(ElementVariable_model)
    @ElementVariable_ns.expect(ElementVariable_model)
    def put(self, id):
        element_update = Element_variable.query.get_or_404(id)
        data = request.get_json() or request.form
        element_update.id_employees = data.get('id_employees', element_update.id_employees)
        element_update.date_debut = data.get('date_debut', element_update.date_debut)
        element_update.date_fin = data.get('date_fin', element_update.date_fin)
        element_update.raison = data.get('raison', element_update.raison)
        element_update.status = data.get('status', element_update.status)
        element_update.est_paye = data.get('est_paye', element_update.est_paye)

        db.session.commit()
        return element_update

    @ElementVariable_ns.marshal_with(ElementVariable_model)
    def delete(self, id):
        element_delete = Element_variable.query.get_or_404(id)
        element_delete.delete()
        return element_delete, 200

@ElementVariable_ns.route('/employe/<int:id_employees>')
class ElementVariableByEmployee(Resource):
    @ElementVariable_ns.marshal_list_with(ElementVariable_model)
    def get(self, id_employees):
        elements = Element_variable.query.filter_by(id_employees=id_employees).all()
        return elements