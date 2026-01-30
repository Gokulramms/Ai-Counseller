# Email verification service
import smtplib
import random
import string
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.core.config import settings
from typing import Dict
import time

# Store OTP codes temporarily (in production, use Redis)
otp_storage: Dict[str, Dict] = {}

def generate_otp() -> str:
    """Generate 6-digit OTP"""
    return ''.join(random.choices(string.digits, k=6))

def send_verification_email(email: str, otp: str) -> bool:
    """Send OTP verification email"""
    try:
        # Create message
        msg = MIMEMultipart('alternative')
        msg['Subject'] = 'Verify Your Email - AI Counsellor'
        msg['From'] = settings.EMAIL_FROM
        msg['To'] = email

        # HTML email body
        html = f"""
        <html>
          <body style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px;">
            <div style="background: linear-gradient(135deg, #0284c7 0%, #c026d3 100%); padding: 30px; border-radius: 10px; text-align: center;">
              <h1 style="color: white; margin: 0;">AI Counsellor</h1>
            </div>
            
            <div style="background: #f8fafc; padding: 30px; border-radius: 10px; margin-top: 20px;">
              <h2 style="color: #1e293b;">Verify Your Email Address</h2>
              <p style="color: #64748b; font-size: 16px;">
                Thank you for signing up! Please use the verification code below to complete your registration:
              </p>
              
              <div style="background: white; padding: 20px; border-radius: 8px; text-align: center; margin: 30px 0;">
                <h1 style="color: #0284c7; font-size: 48px; letter-spacing: 8px; margin: 0;">
                  {otp}
                </h1>
              </div>
              
              <p style="color: #64748b; font-size: 14px;">
                This code will expire in 2 minutes.
              </p>
              
              <p style="color: #64748b; font-size: 14px;">
                If you didn't request this code, please ignore this email.
              </p>
            </div>
            
            <div style="text-align: center; margin-top: 20px; color: #94a3b8; font-size: 12px;">
              <p>© 2024 AI Counsellor. All rights reserved.</p>
            </div>
          </body>
        </html>
        """

        msg.attach(MIMEText(html, 'html'))

        # Send email
        with smtplib.SMTP(settings.SMTP_HOST, settings.SMTP_PORT) as server:
            server.starttls()
            server.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            server.send_message(msg)
        
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False

def store_otp(email: str, otp: str):
    """Store OTP with expiration (2 minutes)"""
    otp_storage[email] = {
        'otp': otp,
        'expires_at': time.time() + 120  # 2 minutes
    }

def verify_otp(email: str, otp: str) -> bool:
    """Verify OTP code"""
    if email not in otp_storage:
        return False
    
    stored = otp_storage[email]
    
    # Check expiration
    if time.time() > stored['expires_at']:
        del otp_storage[email]
        return False
    
    # Check OTP
    if stored['otp'] == otp:
        del otp_storage[email]
        return True
    
    return False
