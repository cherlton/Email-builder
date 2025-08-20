# app.py

from flask import Flask
from flask_cors import CORS  # ✅ this is correct
from routes.donor_routes import donor_bp
from webhook_receiver import webhook_bp

app = Flask(__name__)

# ✅ Enable CORS for all routes
CORS(app)

# Register your blueprints
app.register_blueprint(donor_bp)
app.register_blueprint(webhook_bp)

if __name__ == '__main__':
    app.run(debug=True)
