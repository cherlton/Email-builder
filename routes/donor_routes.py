# routes/donor_routes.py

from flask import Blueprint, request, jsonify
from brevo_client import add_donor_to_brevo

donor_bp = Blueprint('donor_bp', __name__)

@donor_bp.route('/register', methods=['POST'])
def register_donor():
    """
    Register a new donor and sync to Brevo.
    """
    data = request.get_json()

    email = data.get('email')
    first_name = data.get('first_name')
    last_name = data.get('last_name')
    birthday = data.get('birthday')  # Format: YYYY-MM-DD
    interests = data.get('interests')  # List of strings

    try:
        brevo_response = add_donor_to_brevo(
            email=email,
            first_name=first_name,
            last_name=last_name,
            birthday=birthday,
            interests=interests
        )
        return jsonify({
            "message": "Donor registered and synced with Brevo",
            "brevo_response": brevo_response.to_dict()
        }), 201

    except Exception as e:
        return jsonify({
            "message": "Registration failed",
            "error": str(e)
        }), 400
