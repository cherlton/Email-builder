# webhook_receiver.py

from flask import Blueprint, request, jsonify
from config import MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB
import mysql.connector

webhook_bp = Blueprint('webhook_bp', __name__)

def get_db_connection():
    return mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )

@webhook_bp.route('/webhook/brevo', methods=['POST'])
def brevo_webhook():
    data = request.get_json()

    print("Received Brevo webhook:", data)

    event = data.get('event')
    campaign_id = str(data.get('campaign_id'))

    if event and campaign_id:
        conn = get_db_connection()
        cursor = conn.cursor()

        if event == 'open':
            cursor.execute("""
                UPDATE campaigns
                SET open_rate = open_rate + 1
                WHERE campaign_id = %s
            """, (campaign_id,))
        elif event == 'click':
            cursor.execute("""
                UPDATE campaigns
                SET click_rate = click_rate + 1
                WHERE campaign_id = %s
            """, (campaign_id,))

        conn.commit()
        cursor.close()
        conn.close()

    return jsonify({"status": "success"})
