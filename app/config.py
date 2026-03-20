import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "healthdb_dev")
    DB_USER = os.getenv("DB_USER", "healthapp")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")

    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    APP_ENV = os.getenv("APP_ENV", "dev")
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    PORT = int(os.getenv("PORT", "5000"))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "/tmp/healthcare-app.log")
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me")


class DevConfig(Config):
    DEBUG = True
    LOG_LEVEL = "DEBUG"


class QAConfig(Config):
    DEBUG = False
    LOG_LEVEL = "INFO"


class ProdConfig(Config):
    DEBUG = False
    LOG_LEVEL = "WARNING"


config_map = {
    "dev": DevConfig,
    "qa": QAConfig,
    "prod": ProdConfig,
}


def get_config():
    env = os.getenv("APP_ENV", "dev").lower()
    return config_map.get(env, DevConfig)
