from flask import Flask
from routes.authRoute import auth_bp
from routes.userRoute import user_bp
from flask_jwt_extended import JWTManager
from db import db

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://postgres:admin@localhost:5432/flaskapi"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = "abhijit_dev"
db.init_app(app)
jwt = JWTManager(app)
with app.app_context():
    db.create_all()

app.register_blueprint(auth_bp, url_prefix="/api/auth")
app.register_blueprint(user_bp, url_prefix="/api/users")


app.run(debug=True, port=4000)