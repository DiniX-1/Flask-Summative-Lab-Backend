import os
from flask import Flask
from flask_bcrypt import Bcrypt
from flask_migrate import Migrate
from flask_restful import Api
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from datetime import timedelta

# Initialize Flask Application
app = Flask(__name__)

# Basic Application Configuration
app.secret_key = os.environ.get('SECRET_KEY', 'default_fallback_secret_key_12345')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///productivity_app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.json.compact = False

# JWT Specific Configuration
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'jwt_fallback_secret_key_67890')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=1)

# Define custom naming conventions for foreign keys and constraints
metadata = MetaData(naming_convention={
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
})

# Initialize Extensions
db = SQLAlchemy(metadata=metadata)
migrate = Migrate(app, db)
db.init_app(app)

bcrypt = Bcrypt(app)
jwt = JWTManager(app)
api = Api(app)

# Enable CORS for frontend integration
CORS(app)