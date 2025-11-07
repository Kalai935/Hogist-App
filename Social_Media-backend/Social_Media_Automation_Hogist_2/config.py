import os
import logging
from dotenv import load_dotenv

# ------------------------------------------------------------------
# Load environment variables
# ------------------------------------------------------------------
load_dotenv()
logger = logging.getLogger(__name__)


class Config:
    """Global configuration for Social Media Automation (Hogist)"""

    # ------------------------------------------------------------------
    # Paths and folders
    # ------------------------------------------------------------------
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024  # 100 MB

    # ------------------------------------------------------------------
    # Core keys
    # ------------------------------------------------------------------
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    # ------------------------------------------------------------------
    # Database
    # ------------------------------------------------------------------
    DATABASE_PATH = os.getenv("DATABASE_PATH", os.path.join(BASE_DIR, "social_media_assistant.db"))
    DATABASE_URL = f"sqlite:///{os.path.abspath(DATABASE_PATH)}"

    # ------------------------------------------------------------------
    # Redis / Celery
    # ------------------------------------------------------------------
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    CELERY_BROKER_URL = REDIS_URL
    CELERY_RESULT_BACKEND = REDIS_URL

    # ------------------------------------------------------------------
    # Cloudinary
    # ------------------------------------------------------------------
    CLOUDINARY_CLOUD_NAME = os.getenv("CLOUDINARY_CLOUD_NAME")
    CLOUDINARY_API_KEY = os.getenv("CLOUDINARY_API_KEY")
    CLOUDINARY_API_SECRET = os.getenv("CLOUDINARY_API_SECRET")

    # ------------------------------------------------------------------
    # Social Media (Instagram / Facebook)
    # ------------------------------------------------------------------
    INSTAGRAM_USERNAME = os.getenv("INSTAGRAM_USERNAME")
    INSTAGRAM_PASSWORD = os.getenv("INSTAGRAM_PASSWORD")
    INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN")
    INSTAGRAM_BUSINESS_ACCOUNT_ID = os.getenv("INSTAGRAM_BUSINESS_ACCOUNT_ID")

    FACEBOOK_PAGE_ACCESS_TOKEN = os.getenv("FACEBOOK_PAGE_ACCESS_TOKEN")
    FACEBOOK_PAGE_ID = os.getenv("FACEBOOK_PAGE_ID")
    FACEBOOK_APP_ID = os.getenv("FACEBOOK_APP_ID")
    FACEBOOK_APP_SECRET = os.getenv("FACEBOOK_APP_SECRET")

    GRAPH_API_VERSION = "v19.0"
    GRAPH_API_BASE_URL = f"https://graph.facebook.com/{GRAPH_API_VERSION}/"

    # ------------------------------------------------------------------
    # Email / SMTP
    # ------------------------------------------------------------------
    SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", 587))
    SMTP_USERNAME = os.getenv("SMTP_USERNAME")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
    SMTP_USE_TLS = os.getenv("SMTP_USE_TLS", "true").lower() == "true"
    SMTP_FROM_NAME = os.getenv("SMTP_FROM_NAME", "Hogist Mailer")
    SMTP_FROM_EMAIL = os.getenv("SMTP_FROM_EMAIL")

    # ------------------------------------------------------------------
    # Brevo (email API)
    # ------------------------------------------------------------------
    BREVO_API_KEY = os.getenv("BREVO_API_KEY")
    BREVO_API_URL = "https://api.brevo.com/v3/smtp/email"
    DEFAULT_SENDER_NAME = os.getenv("DEFAULT_SENDER_NAME", "HOGIST")
    DEFAULT_SENDER_EMAIL = os.getenv("DEFAULT_SENDER_EMAIL", "support@hogist.com")

    EMAIL_RATE_LIMIT = int(os.getenv("EMAIL_RATE_LIMIT", "10"))
    EMAIL_BATCH_SIZE = int(os.getenv("EMAIL_BATCH_SIZE", "50"))

    # ------------------------------------------------------------------
    # MongoDB
    # ------------------------------------------------------------------
    MONGODB_URL = os.getenv("MONGODB_URL")
    DATABASE_NAME = os.getenv("DATABASE_NAME", "social_media_assistant")

    # ------------------------------------------------------------------
    # Facebook Analytics metrics
    # ------------------------------------------------------------------
    FACEBOOK_PAGE_METRICS = [
        "page_impressions",
        "page_engaged_users",
        "page_posts_impressions",
        "page_posts_impressions_unique",
        "page_fan_adds_unique",
        "page_fan_removes_unique",
        "page_views_total",
        "page_actions_post_reactions_total",
    ]

    FACEBOOK_POST_METRICS = [
        "post_impressions",
        "post_impressions_unique",
        "post_engaged_users",
        "post_reactions_by_type_total",
        "post_clicks_by_type",
        "post_video_complete_views_organic",
        "post_video_views_organic",
    ]

    # ------------------------------------------------------------------
    # Utility Methods
    # ------------------------------------------------------------------
    @classmethod
    def validate_credentials(cls):
        """Validate required credentials"""
        missing = []
        if not all([cls.INSTAGRAM_USERNAME, cls.INSTAGRAM_PASSWORD, cls.INSTAGRAM_ACCESS_TOKEN]):
            missing.append("Instagram credentials (USERNAME, PASSWORD, ACCESS_TOKEN)")
        if not all([cls.FACEBOOK_PAGE_ACCESS_TOKEN, cls.FACEBOOK_PAGE_ID]):
            missing.append("Facebook credentials (PAGE_ACCESS_TOKEN, PAGE_ID)")

        if missing:
            logger.error(f"Missing credentials: {', '.join(missing)}")
            return False
        return True

    @classmethod
    def get_platform_credentials(cls, platform: str):
        """Return credentials for a platform"""
        if platform.lower() == "instagram":
            return {
                "username": cls.INSTAGRAM_USERNAME,
                "password": cls.INSTAGRAM_PASSWORD,
                "access_token": cls.INSTAGRAM_ACCESS_TOKEN,
            }
        elif platform.lower() == "facebook":
            return {
                "page_access_token": cls.FACEBOOK_PAGE_ACCESS_TOKEN,
                "page_id": cls.FACEBOOK_PAGE_ID,
            }
        raise ValueError(f"Unknown platform: {platform}")

    @classmethod
    def get_long_lived_token(cls, platform="instagram"):
        """Exchange token for long-lived version"""
        import requests

        token = cls.INSTAGRAM_ACCESS_TOKEN if platform == "instagram" else cls.FACEBOOK_PAGE_ACCESS_TOKEN
        if not (cls.FACEBOOK_APP_ID and cls.FACEBOOK_APP_SECRET and token):
            return token
        try:
            url = f"{cls.GRAPH_API_BASE_URL}oauth/access_token"
            params = {
                "grant_type": "fb_exchange_token",
                "client_id": cls.FACEBOOK_APP_ID,
                "client_secret": cls.FACEBOOK_APP_SECRET,
                "fb_exchange_token": token,
            }
            response = requests.get(url, params=params)
            if response.ok:
                return response.json().get("access_token", token)
        except Exception as e:
            logger.error(f"Error exchanging token: {e}")
        return token

    @classmethod
    def get_sqlite_url(cls):
        """Print and return the full SQLite URL"""
        full_url = f"sqlite:///{os.path.abspath(cls.DATABASE_PATH)}"
        print(f"✅ Using SQLite DB at: {full_url}")
        return full_url
