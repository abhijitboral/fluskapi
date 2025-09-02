from flask import Blueprint
from controllers.authController import Auth

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    return Auth.login()

@auth_bp.route("/register", methods=["POST"])
def register():
    return Auth.register()

@auth_bp.route('/logout', methods=["POST"])
def logout():
    return Auth.logout()