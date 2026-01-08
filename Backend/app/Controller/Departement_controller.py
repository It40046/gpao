from flask import request
from flask_restx import Namespace, Resource, fields
from ..Model.Departement_model import Departement
from ..Config.exts import db

Departement_ns = Namespace('Departement', description="Gestion des départements de l'entreprise")

Departement_model = Departement_ns.model(
    "Departement",
    {
        "id_departement": fields.Integer(readOnly=True),
        "nom_departement": fields.String(required=True, description="Nom du département (ex: Ressources Humaines, IT)"),
    },
)

@Departement_ns.route("/")
class DepartementList(Resource):
    @Departement_ns.marshal_list_with(Departement_model)
    def get(self):
        all_departements = Departement.query.all()
        return all_departements

    @Departement_ns.marshal_with(Departement_model)
    @Departement_ns.expect(Departement_model)
    def post(self):
        data = request.get_json() or request.form
        exist = Departement.query.filter_by(nom_departement=data.get('nom_departement')).first()
        if exist:
            return {"message": "Ce département existe déjà"}, 400

        new_departement = Departement(
            nom_departement=data.get('nom_departement')
        )
        
        new_departement.save()
        return new_departement, 201

@Departement_ns.route('/<int:id>')
class DepartementResource(Resource):
    @Departement_ns.marshal_with(Departement_model)
    def get(self, id):
        departement = Departement.query.get_or_404(id)
        return departement

    @Departement_ns.marshal_with(Departement_model)
    @Departement_ns.expect(Departement_model)
    def put(self, id):
        departement_update = Departement.query.get_or_404(id)
        data = request.get_json() or request.form

        departement_update.nom_departement = data.get('nom_departement', departement_update.nom_departement)

        db.session.commit()
        return departement_update

    @Departement_ns.marshal_with(Departement_model)
    def delete(self, id):
        departement_delete = Departement.query.get_or_404(id)
        if departement_delete.employees:
             return {"message": "Impossible de supprimer : Des employés sont rattachés à ce département"}, 400

        departement_delete.delete()
        return departement_delete, 200