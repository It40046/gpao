from flask import request
from flask_restx import Namespace, Resource, fields
from ..Model.Contrat_model import Contrat
from ..Config.exts import db

Contrat_ns = Namespace('Contrat', description="Gestion des contrats de travail")

Contrat_model = Contrat_ns.model(
    "Contrat",
    {
        "id_contrat": fields.Integer(readOnly=True),
        "id_employees": fields.Integer(required=True, description="ID de l'employé lié"),
        "date_debut": fields.Date(required=True, description="Date de début (YYYY-MM-DD)"),
        "date_fin": fields.Date(description="Date de fin (YYYY-MM-DD, null si CDI)"),
        "type_contrat": fields.String(required=True, description="Type (CDI, CDD, Stage...)"),
        "salaire_base": fields.Float(required=True, description="Salaire brut de base"),
        "heure_sup": fields.Float(description="Taux horaire ou montant heures sup"),
        "actif": fields.Boolean(default=True, description="Est-ce le contrat actuel ?"),
    },
)

@Contrat_ns.route("/")
class ContratList(Resource):
    @Contrat_ns.marshal_list_with(Contrat_model)
    def get(self):
        all_contrats = Contrat.query.all()
        return all_contrats

    @Contrat_ns.marshal_with(Contrat_model)
    @Contrat_ns.expect(Contrat_model)
    def post(self):
        data = request.get_json() or request.form

        new_contrat = Contrat(
            id_employees=data.get('id_employees'),
            date_debut=data.get('date_debut'),
            date_fin=data.get('date_fin'),
            type_contrat=data.get('type_contrat'),
            salaire_base=data.get('salaire_base'),
            heure_sup=data.get('heure_sup', 0.0),
            actif=data.get('actif', True)
        )
        
        new_contrat.save()
        return new_contrat, 201

@Contrat_ns.route('/<int:id>')
class ContratResource(Resource):
    @Contrat_ns.marshal_with(Contrat_model)
    def get(self, id):
        contrat = Contrat.query.get_or_404(id)
        return contrat

    @Contrat_ns.marshal_with(Contrat_model)
    @Contrat_ns.expect(Contrat_model)
    def put(self, id):
        contrat_update = Contrat.query.get_or_404(id)
        data = request.get_json() or request.form

        contrat_update.id_employees = data.get('id_employees', contrat_update.id_employees)
        contrat_update.date_debut = data.get('date_debut', contrat_update.date_debut)
        contrat_update.date_fin = data.get('date_fin', contrat_update.date_fin)
        contrat_update.type_contrat = data.get('type_contrat', contrat_update.type_contrat)
        contrat_update.salaire_base = data.get('salaire_base', contrat_update.salaire_base)
        contrat_update.heure_sup = data.get('heure_sup', contrat_update.heure_sup)
        contrat_update.actif = data.get('actif', contrat_update.actif)

        db.session.commit()
        return contrat_update

    @Contrat_ns.marshal_with(Contrat_model)
    def delete(self, id):
        contrat_delete = Contrat.query.get_or_404(id)
        contrat_delete.delete()
        return contrat_delete, 200

@Contrat_ns.route('/employe/<int:id_employees>')
class ContratByEmployee(Resource):
    @Contrat_ns.marshal_list_with(Contrat_model)
    def get(self, id_employees):
        contrats = Contrat.query.filter_by(id_employees=id_employees).all()
        return contrats