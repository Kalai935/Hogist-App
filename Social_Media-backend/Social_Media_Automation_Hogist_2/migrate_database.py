from sqlalchemy import create_engine, text, MetaData, Table, Column, String, DateTime, Boolean, JSON, Text
import logging
from datetime import datetime, timezone
from Social_Media_Automation_Hogist_2.app.config import Config

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

def run_migrations():
    """Run database migrations for scheduled_posts"""
    try:
        # ✅ Connect to the correct DB
        engine = create_engine(Config.get_sqlite_url())
        metadata = MetaData()

        # ✅ Define the full schema for new DBs
        scheduled_posts = Table(
            'scheduled_posts', metadata,
            Column('id', String, primary_key=True),
            Column('media_urls', JSON, nullable=False),
            Column('media_type', String, nullable=False),
            Column('caption', Text, nullable=False),
            Column('scheduled_time', DateTime(timezone=True), nullable=False),
            Column('username', String, nullable=False),
            Column('status', String, default='scheduled'),
            Column('celery_task_id', String, nullable=True),
            Column('posting_attempt_at', DateTime(timezone=True), nullable=True),
            Column('error_message', Text, nullable=True),
            Column('media_id', String, nullable=True),
            Column('created_at', DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)),
            Column('updated_at', DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)),
            Column('cloudinary_public_ids', JSON, nullable=True),
            Column('is_facebook', Boolean, default=False),
            Column('platforms', String, default='Instagram'),
            Column('archived', Boolean, default=False)  # ✅ new archive column
        )

        # ✅ Create table if not exists
        metadata.create_all(engine)
        logger.info("Ensured scheduled_posts table exists")

        # ✅ Run migrations for existing DBs
        with engine.connect() as conn:
            # Fetch current column list
            result = conn.execute(text("PRAGMA table_info(scheduled_posts)"))
            columns = [row[1] for row in result.fetchall()]
            logger.info(f"Existing columns: {columns}")

            # Add missing 'platforms' column
            if 'platforms' not in columns:
                logger.info("Adding 'platforms' column to scheduled_posts table")
                conn.execute(text("""
                    ALTER TABLE scheduled_posts 
                    ADD COLUMN platforms TEXT DEFAULT 'Instagram'
                """))
                conn.commit()
                logger.info("Added 'platforms' column")

            # Add missing 'archived' column
            if 'archived' not in columns:
                logger.info("Adding 'archived' column to scheduled_posts table")
                conn.execute(text("""
                    ALTER TABLE scheduled_posts 
                    ADD COLUMN archived BOOLEAN DEFAULT 0
                """))
                conn.commit()
                logger.info("Added 'archived' column")

            # Update existing records with platform info
            logger.info("Updating existing records with platform information")
            conn.execute(text("""
                UPDATE scheduled_posts 
                SET platforms = CASE 
                    WHEN is_facebook = 1 THEN 'Facebook'
                    ELSE 'Instagram'
                END
            """))
            conn.commit()
            logger.info("Platform values updated")

        logger.info("🎯 Migrations completed successfully")
        return True

    except Exception as e:
        logger.error(f"Error running migrations: {str(e)}", exc_info=True)
        return False


if __name__ == "__main__":
    run_migrations()