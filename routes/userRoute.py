from flask import Blueprint
from controllers.userController import Users
from flask_jwt_extended import jwt_required
user_bp = Blueprint("user_bp", __name__)

@user_bp.route('/all',methods=["GET"])
@jwt_required()
def get_all_users():
    return Users.get_users()
