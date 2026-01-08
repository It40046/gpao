import os
from decouple import config

class Config:
    MAX_CONTENT_LENGTH = 600 * 1024 * 1024
    SECRET_KEY = config('SECRET_KEY')
    SQLALCHEMY_TRACK_MODIFICATIONS = config('SQLALCHEMY_TRACK_MODIFICATIONS', cast=bool)
    REDIS_URL = config('REDIS_URL', default='redis://127.0.0.1:6379/0')

    CELERY_BROKER_URL = REDIS_URL
    CELERY_RESULT_BACKEND = REDIS_URL
    CELERY_TASK_SERIALIZER = 'json'
    CELERY_ACCEPT_CONTENT = ['json']
    CELERY_RESULT_SERIALIZER = 'json'
    CELERY_DISABLE_RATE_LIMITS = True
    CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True

class DevConfig(Config):
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@127.0.0.1/vidamg1_gpao"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True
    SQLALCHEMY_ECHO = True
    CELERY_BROKER_URL = 'redis://localhost:6379/0'
    CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'