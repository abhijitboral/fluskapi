from flask import request, jsonify
from db import db
from models.user import User
from helper.helpers import Helper
from schemas.user_schema import UserSchema
from flask_jwt_extended import create_access_token,get_jwt,jwt_required

helper_obj = Helper()
user_schema = UserSchema()
class Auth:
    @staticmethod
    def login():
        data = request.get_json()
        if not data or not data.get("email") or not data.get("password"):
            return jsonify({"error": "Email and password are required"}), 400

        user = User.query.filter_by(email=data['email']).first()
        if not user:
            return jsonify({"error": "Invalid email or password"}), 401
        if not user.check_password(data["password"]):
            return jsonify({"error": "Invalid email or password"}), 401
        
        try:
            # access_token = create_access_token(identity={"id": str(user.id), "email": user.email, "role": user.role})
            access_token = create_access_token(identity=str(user.id),
                                additional_claims={
                                "email": user.email,
                                "role": user.role
                            }
                        )
            
        except Exception as err:
            return jsonify({"errors":err.args[0]}), 500
        
        return jsonify({
            "message": "Login successful",
            "access_token": access_token,
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "role": user.role
            }
        }), 200
    
    @staticmethod
    def register():
        data = request.get_json()
        
        errors = user_schema.validate(data)
        if errors:
            return jsonify({"errors": errors}), 400
        
        try:
            new_user = helper_obj.create_form_dict(User, data)
            new_user.set_password(data["password"])
            db.session.add(new_user)
            db.session.commit()
        except Exception as err:
            db.session.rollback()
            return jsonify({"errors":err.args[0]}), 500
        
        return jsonify({'status':'success','data':user_schema.dump(new_user)}), 201
    
    @staticmethod
    @jwt_required()
    def logout():
        blacklist = set()
        jti = get_jwt()["jti"]
        blacklist.add(jti)
        return jsonify({'status':'success','msg':'Successfully logged out'}), 200