import motor.motor_asyncio
from app.config import settings
import logging

# Configure logging
logger = logging.getLogger(__name__)

# MongoDB connection
try:
    client = motor.motor_asyncio.AsyncIOMotorClient(settings.MONGO_URI)
    db = client[settings.DATABASE_NAME]
    
    # Test connection
    async def test_connection():
        try:
            await client.admin.command('ping')
            logger.info("Successfully connected to MongoDB!")
            return True
        except Exception as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            return False
    
except Exception as e:
    logger.error(f"Failed to initialize MongoDB client: {e}")
    client = None
    db = None

# Database collections
users_collection = db.users if db is not None else None
resumes_collection = db.resumes if db is not None else None
jobs_collection = db.jobs if db is not None else None
cover_letters_collection = db.cover_letters if db is not None else None
interviews_collection = db.interviews if db is not None else None
gap_analyses_collection = db.gap_analyses if db is not None else None
study_materials_collection = db.study_materials if db is not None else None
