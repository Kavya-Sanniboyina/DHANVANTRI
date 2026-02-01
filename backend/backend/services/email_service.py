import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os

class EmailService:
    def __init__(self):
        self.smtp_host = os.getenv("SMTP_HOST", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.smtp_user = os.getenv("SMTP_USER", "")
        self.smtp_password = os.getenv("SMTP_PASSWORD", "")

    def send_wellness_report(self, to_email: str, streak_data: dict, daily_log: dict):
        if not self.smtp_user or not self.smtp_password:
            print("Warning: SMTP credentials not set. Skipping email.")
            return False

        subject = f"Your Aura Wellness Update - {daily_log.get('date')}"
        
        # Create HTML Body
        html = f"""
        <html>
            <body style="font-family: Arial, sans-serif; color: #333;">
                <div style="max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #eee; border-radius: 10px;">
                    <h2 style="color: #D4A373;">Namaste! 🙏</h2>
                    <p>Here is your daily wellness summary for {daily_log.get('date')}:</p>
                    
                    <div style="background-color: #f9f9f9; padding: 15px; border-radius: 8px; margin-bottom: 20px;">
                        <h3 style="margin-top: 0;">Daily Stats</h3>
                        <ul style="list-style: none; padding-left: 0;">
                            <li><strong>💧 Water:</strong> {daily_log.get('water')} glasses</li>
                            <li><strong>💤 Sleep:</strong> {daily_log.get('sleep')} hours</li>
                            <li><strong>🏋️ Exercise:</strong> {"✅ Done" if daily_log.get('exercise') else "❌ Missed"}</li>
                            <li><strong>🧘 Meditation:</strong> {"✅ Done" if daily_log.get('meditation') else "❌ Missed"}</li>
                            <li><strong>🥗 Diet:</strong> {"✅ Followed" if daily_log.get('dietFollowed') else "❌ Missed"}</li>
                        </ul>
                    </div>

                    <h3>Current Streaks 🔥</h3>
                    <p>Exercise: {streak_data.get('exercise')} days</p>
                    <p>Meditation: {streak_data.get('meditation')} days</p>
                    <p>Diet: {streak_data.get('diet')} days</p>

                    <p style="margin-top: 30px; font-size: 12px; color: #888;">
                        Keep up the great work on your journey to holistic health!
                        <br>
                        - Aura Vitality Guide
                    </p>
                </div>
            </body>
        </html>
        """

        msg = MIMEMultipart()
        msg['From'] = self.smtp_user
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(html, 'html'))

        try:
            server = smtplib.SMTP(self.smtp_host, self.smtp_port)
            server.starttls()
            server.login(self.smtp_user, self.smtp_password)
            server.send_message(msg)
            server.quit()
            print(f"Successfully sent email to {to_email}")
            return True
        except Exception as e:
            print(f"Failed to send email: {e}")
            return False
