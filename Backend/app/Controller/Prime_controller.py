from flask import request
from flask_restx import Namespace, Resource, fields
from ..Model.Prime_model import Prime
from ..Config.exts import db

Prime_ns = Namespace('Prime', description="Gestion des primes et bonus sur salaire")

Prime_model = Prime_ns.model(
    "Prime",
    {
        "id_prime": fields.Integer(readOnly=True),
        "id_bulletin_paies": fields.Integer(required=True, description="ID du bulletin de paie lié"),
        "description": fields.String(required=True, description="Motif de la prime (ex: Prime de fin d'année)"),
        "montant": fields.Float(required=True, description="Montant de la prime"),
    },
)

@Prime_ns.route("/")
class PrimeList(Resource):
    @Prime_ns.marshal_list_with(Prime_model)
    def get(self):
        all_primes = Prime.query.all()
        return all_primes

    @Prime_ns.marshal_with(Prime_model)
    @Prime_ns.expect(Prime_model)
    def post(self):
        data = request.get_json() or request.form

        new_prime = Prime(
            id_bulletin_paies=data.get('id_bulletin_paies'),
            description=data.get('description'),
            montant=data.get('montant')
        )
        
        new_prime.save()
        return new_prime, 201

@Prime_ns.route('/<int:id>')
class PrimeResource(Resource):
    @Prime_ns.marshal_with(Prime_model)
    def get(self, id):
        prime = Prime.query.get_or_404(id)
        return prime

    @Prime_ns.marshal_with(Prime_model)
    @Prime_ns.expect(Prime_model)
    def put(self, id):
        prime_update = Prime.query.get_or_404(id)
        data = request.get_json() or request.form
        prime_update.id_bulletin_paies = data.get('id_bulletin_paies', prime_update.id_bulletin_paies)
        prime_update.description = data.get('description', prime_update.description)
        prime_update.montant = data.get('montant', prime_update.montant)

        db.session.commit()
        return prime_update

    @Prime_ns.marshal_with(Prime_model)
    def delete(self, id):
        prime_delete = Prime.query.get_or_404(id)
        prime_delete.delete()
        return prime_delete, 200

@Prime_ns.route('/bulletin/<int:id_bulletin_paies>')
class PrimesByBulletin(Resource):
    @Prime_ns.marshal_list_with(Prime_model)
    def get(self, id_bulletin_paies):
        primes = Prime.query.filter_by(id_bulletin_paies=id_bulletin_paies).all()
        return primes