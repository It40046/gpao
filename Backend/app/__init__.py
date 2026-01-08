from flask import Flask, make_response
from flask_restx import Api
from .Config.config import DevConfig
from celery import Celery
from .Config.exts import db, jwt
from flask_cors import CORS
from json import dumps
from decimal import Decimal
from flask_migrate import Migrate
import os
from .Controller.Bulletin_paies_controller import Bulletin_ns
from .Controller.Element_variable_controller import ElementVariable_ns
from .Controller.Employe_controller import Employee_ns
from .Controller.Prime_controller import Prime_ns
from .Controller.Departement_controller import Departement_ns
from .Controller.Contrat_controller import Contrat_ns


def output_json(data, code, headers=None):
    def custom_serializer(obj):
        if isinstance(obj, Decimal):
            return float(obj)
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        raise TypeError(f"Object of type {obj.__class__.__name__} is not JSON serializable")

    dumped = dumps(data, default=custom_serializer) + "\n"
    resp = make_response(dumped, code)
    resp.headers.extend(headers or {})
    resp.headers['Content-Type'] = 'application/json'
    return resp

migrate = Migrate()
CELERY_BROKER_URL = 'redis://redis:6379/0'
CELERY_RESULT_BACKEND = 'redis://redis:6379/0'
celery = Celery(
    __name__,
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND
)
def create_app():
    app = Flask(__name__)
    app.config['MAX_CONTENT_LENGTH'] = 600 * 1024 * 1024
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'uploads')
    app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
    app.config.from_object(DevConfig)

    # app.config['JWT_SECRET_KEY'] = app.config.get('SECRET_KEY')
    # app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=30)
    # app.config['JWT_REFRESH_TOKEN_EXPIRES'] = timedelta(days=30)
    app.config.update(
        CELERY_BROKER_URL=CELERY_BROKER_URL,
        CELERY_RESULT_BACKEND=CELERY_RESULT_BACKEND
    )

    celery.conf.update(app.config)
    db.init_app(app)
    jwt.init_app(app)

    migrate.init_app(app, db)
    print(app.config['MAX_CONTENT_LENGTH'])
    CORS(app, resources={r"/*": {"origins": "*"}},

         methods=["GET", "POST", "PUT", "DELETE", "OPTIONS","PATCH"],
         allow_headers=["Content-Type", "Authorization"],
         expose_headers=["Authorization"],
         supports_credentials=True)
    api = Api(app, doc="/docs")
    authorizations = {
        "apikey": {
            "type": "apiKey",
            "in": "header",
            "name": "Authorization",
            "description": "Tapez 'Bearer ' suivi de votre token"
        }
    }
    api.add_namespace(Bulletin_ns)
    api.add_namespace(ElementVariable_ns)
    api.add_namespace(Employee_ns)
    api.add_namespace(Prime_ns)
    api.add_namespace(Contrat_ns)
    api.add_namespace(Departement_ns)
    # api.representations['application/json'] = output_json
    return app