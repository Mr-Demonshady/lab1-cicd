import os
import logging
import smtplib
from email.message import EmailMessage

LOG_FILE = "app.log"

def setup_logger():
    logger = logging.getLogger("lab1")
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    # Console handler
    ch = logging.StreamHandler()
    ch.setFormatter(formatter)

    # File handler
    fh = logging.FileHandler(LOG_FILE)
    fh.setFormatter(formatter)

    # Avoid duplicate handlers if re-run
    if not logger.handlers:
        logger.addHandler(ch)
        logger.addHandler(fh)

    return logger

logger = setup_logger()

def send_email_alert(subject: str, body: str):
    """
    SMTP configuration is read from environment variables.
    Required env vars:
      SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, ALERT_TO
    Optional:
      ALERT_FROM (defaults to SMTP_USER)
    """
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_pass = os.getenv("SMTP_PASS")
    alert_to = os.getenv("ALERT_TO")
    alert_from = os.getenv("ALERT_FROM", smtp_user)

    # If not configured, just log and skip (important for CI without secrets)
    if not all([smtp_host, smtp_user, smtp_pass, alert_to, alert_from]):
        logger.warning("Email not sent (SMTP env vars not fully set).")
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = alert_from
    msg["To"] = alert_to
    msg.set_content(body)

    with smtplib.SMTP(smtp_host, smtp_port) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        server.send_message(msg)

def main():
    logger.info("App started.")

    # For exam/testing: you can force an error by setting FORCE_ERROR=1
    force_error = os.getenv("FORCE_ERROR", "0") == "1"
    if force_error:
        raise RuntimeError("Forced error for testing email + logging.")

    # Normal behavior
    logger.info("App running successfully.")
    print("Hello from Lab1 CI/CD App!")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        err_msg = f"Application error: {e}"
        logger.exception(err_msg)

        send_email_alert(
            subject="Lab1 Alert: Application Error",
            body=err_msg
        )

        # Non-zero exit so CI/Docker detects failure
        raise
