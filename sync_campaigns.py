import sib_api_v3_sdk
from config import BREVO_API_KEY, MYSQL_HOST, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB
import mysql.connector

# Configure Brevo API
configuration = sib_api_v3_sdk.Configuration()
configuration.api_key['api-key'] = BREVO_API_KEY

api_client = sib_api_v3_sdk.ApiClient(configuration)
email_campaigns_api = sib_api_v3_sdk.EmailCampaignsApi(api_client)

def get_db_connection():
    return mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )

def sync_campaigns():
    print("Starting Brevo campaign sync...")

    try:
        # Get all campaigns (max 100 per page)
        result = email_campaigns_api.get_email_campaigns(limit=100)
        campaigns = result.campaigns

        for c in campaigns:
            campaign_id = c['id']
            name = c.get('name')
            subject = c.get('subject')
            send_date = c.get('scheduled_at') or c.get('sent_date')
            status = c.get('status')

            # Get full campaign details to access stats & body
            details = email_campaigns_api.get_email_campaign(campaign_id)

            # Stats
            stats = details.statistics
            if stats:
                global_stats = stats.get('global_stats', {})
                delivered = global_stats.get('delivered', 0)
                opens = global_stats.get('unique_opens', 0)
                clicks = global_stats.get('unique_clicks', 0)
            else:
                delivered = opens = clicks = 0

            open_rate = (opens / delivered) * 100 if delivered > 0 else 0
            click_rate = (clicks / delivered) * 100 if delivered > 0 else 0

            # ✅ Get HTML body
            html_content = getattr(details, 'html_content', None)

            # Insert or update DB
            conn = get_db_connection()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO campaigns (campaign_id, name, subject, send_date, status, open_rate, click_rate, html_content)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    name = VALUES(name),
                    subject = VALUES(subject),
                    send_date = VALUES(send_date),
                    status = VALUES(status),
                    open_rate = VALUES(open_rate),
                    click_rate = VALUES(click_rate),
                    html_content = VALUES(html_content)
            """, (campaign_id, name, subject, send_date, status, open_rate, click_rate, html_content))

            conn.commit()
            cursor.close()
            conn.close()

            print(f"Synced campaign ID: {campaign_id} - {name}")

    except Exception as e:
        print(f"Error during sync: {e}")

if __name__ == "__main__":
    sync_campaigns()
