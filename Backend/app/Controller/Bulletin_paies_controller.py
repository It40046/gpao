from flask import request
from flask_restx import Namespace, Resource, fields
from ..Model.Bulletin_paies_model import Bulletin_paies
from ..Config.exts import db
from datetime import datetime

Bulletin_ns = Namespace('Bulletin_paies', description="Gestion des fiches de paie")

Bulletin_model = Bulletin_ns.model(
    "Bulletin_paies",
    {
        "id_bulletin_paies": fields.Integer(readOnly=True),
        "id_employees": fields.Integer(required=True, description="ID de l'employé"),
        "mois": fields.String(required=True, description="Mois concerné (ex: Janvier 2024)"),
        "date_paiement": fields.Date(description="Date du versement"),
        "salaire_de_base": fields.Float(required=True, description="Salaire brut avant calculs"),
        "salaire_a_paie": fields.Float(required=True, description="Total imposable ou intermédiaire"),
        "salaire_net": fields.Float(required=True, description="Net à payer"),
        "details": fields.String(description="Détails du calcul (JSON ou Texte)"),
    },
)

@Bulletin_ns.route("/")
class BulletinList(Resource):
    @Bulletin_ns.marshal_list_with(Bulletin_model)
    def get(self):
        all_bulletins = Bulletin_paies.query.all()
        return all_bulletins

    @Bulletin_ns.marshal_with(Bulletin_model)
    @Bulletin_ns.expect(Bulletin_model)
    def post(self):
        data = request.get_json() or request.form

        date_paiement_val = data.get('date_paiement')
        if not date_paiement_val:
            date_paiement_val = datetime.utcnow().date()

        new_bulletin = Bulletin_paies(
            id_employees=data.get('id_employees'),
            mois=data.get('mois'),
            date_paiement=date_paiement_val,
            salaire_de_base=data.get('salaire_de_base'),
            salaire_a_paie=data.get('salaire_a_paie'),
            salaire_net=data.get('salaire_net'),
            details=data.get('details')
        )
        
        new_bulletin.save()
        return new_bulletin, 201

@Bulletin_ns.route('/<int:id>')
class BulletinResource(Resource):
    @Bulletin_ns.marshal_with(Bulletin_model)
    def get(self, id):
        bulletin = Bulletin_paies.query.get_or_404(id)
        return bulletin

    @Bulletin_ns.marshal_with(Bulletin_model)
    @Bulletin_ns.expect(Bulletin_model)
    def put(self, id):
        bulletin_update = Bulletin_paies.query.get_or_404(id)
        data = request.get_json() or request.form

        bulletin_update.id_employees = data.get('id_employees', bulletin_update.id_employees)
        bulletin_update.mois = data.get('mois', bulletin_update.mois)
        bulletin_update.date_paiement = data.get('date_paiement', bulletin_update.date_paiement)
        bulletin_update.salaire_de_base = data.get('salaire_de_base', bulletin_update.salaire_de_base)
        bulletin_update.salaire_a_paie = data.get('salaire_a_paie', bulletin_update.salaire_a_paie)
        bulletin_update.salaire_net = data.get('salaire_net', bulletin_update.salaire_net)
        bulletin_update.details = data.get('details', bulletin_update.details)

        db.session.commit()
        return bulletin_update

    @Bulletin_ns.marshal_with(Bulletin_model)
    def delete(self, id):
        bulletin_delete = Bulletin_paies.query.get_or_404(id)
        bulletin_delete.delete()
        return bulletin_delete, 200

@Bulletin_ns.route('/employe/<int:id_employees>')
class BulletinByEmployee(Resource):
    @Bulletin_ns.marshal_list_with(Bulletin_model)
    def get(self, id_employees):
        bulletins = Bulletin_paies.query.filter_by(id_employees=id_employees).all()
        return bulletins