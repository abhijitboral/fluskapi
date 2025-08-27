from flask import jsonify
from models.user import User

class Users:
    @staticmethod
    def get_users():
        users = User.query.all()
        result = []
        for user in users:
            result.append({
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "role": user.role
            })

        return jsonify(result), 200