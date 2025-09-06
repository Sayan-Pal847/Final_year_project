"""
Database initialization script for CareerCraft
"""
import asyncio
import logging
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def init_database():
    """Initialize database with collections and indexes"""
    try:
        # Connect to MongoDB
        client = AsyncIOMotorClient(settings.MONGO_URI)
        db = client[settings.DATABASE_NAME]
        
        # Test connection
        await client.admin.command('ping')
        logger.info("✅ Successfully connected to MongoDB!")
        
        # Create collections with validation schemas
        collections = {
            'users': {
                'validator': {
                    '$jsonSchema': {
                        'bsonType': 'object',
                        'required': ['email', 'password'],
                        'properties': {
                            'email': {'bsonType': 'string', 'pattern': '^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\\.[a-zA-Z]{2,}$'},
                            'password': {'bsonType': 'string', 'minLength': 6},
                            'name': {'bsonType': 'string'},
                            'skills': {'bsonType': 'array', 'items': {'bsonType': 'string'}},
                            'role': {'bsonType': 'string'},
                            'created_at': {'bsonType': 'date'},
                            'updated_at': {'bsonType': 'date'}
                        }
                    }
                }
            },
            'resumes': {
                'validator': {
                    '$jsonSchema': {
                        'bsonType': 'object',
                        'required': ['user_id', 'filename'],
                        'properties': {
                            'user_id': {'bsonType': 'string'},
                            'filename': {'bsonType': 'string'},
                            'content': {'bsonType': 'string'},
                            'parsed_data': {'bsonType': 'object'},
                            'analysis': {'bsonType': 'object'},
                            'created_at': {'bsonType': 'date'},
                            'updated_at': {'bsonType': 'date'}
                        }
                    }
                }
            },
            'jobs': {
                'validator': {
                    '$jsonSchema': {
                        'bsonType': 'object',
                        'required': ['title', 'company'],
                        'properties': {
                            'title': {'bsonType': 'string'},
                            'company': {'bsonType': 'string'},
                            'location': {'bsonType': 'string'},
                            'description': {'bsonType': 'string'},
                            'requirements': {'bsonType': 'array', 'items': {'bsonType': 'string'}},
                            'skills': {'bsonType': 'array', 'items': {'bsonType': 'string'}},
                            'created_at': {'bsonType': 'date'},
                            'updated_at': {'bsonType': 'date'}
                        }
                    }
                }
            }
        }
        
        # Create collections
        for collection_name, config in collections.items():
            try:
                # Check if collection exists
                if collection_name not in await db.list_collection_names():
                    await db.create_collection(collection_name, validator=config['validator'])
                    logger.info(f"✅ Created collection: {collection_name}")
                else:
                    logger.info(f"ℹ️  Collection already exists: {collection_name}")
            except Exception as e:
                logger.warning(f"⚠️  Could not create collection {collection_name}: {e}")
        
        # Create indexes for better performance
        indexes = [
            # Users collection indexes
            ('users', [('email', 1)], {'unique': True}),
            ('users', [('created_at', -1)], {}),
            
            # Resumes collection indexes
            ('resumes', [('user_id', 1)], {}),
            ('resumes', [('created_at', -1)], {}),
            
            # Jobs collection indexes
            ('jobs', [('title', 'text'), ('description', 'text')], {}),
            ('jobs', [('company', 1)], {}),
            ('jobs', [('skills', 1)], {}),
            ('jobs', [('created_at', -1)], {}),
        ]
        
        for collection_name, index_spec, options in indexes:
            try:
                await db[collection_name].create_index(index_spec, **options)
                logger.info(f"✅ Created index for {collection_name}: {index_spec}")
            except Exception as e:
                logger.warning(f"⚠️  Could not create index for {collection_name}: {e}")
        
        # Insert sample data
        await insert_sample_data(db)
        
        logger.info("🎉 Database initialization completed successfully!")
        
    except Exception as e:
        logger.error(f"❌ Database initialization failed: {e}")
        raise
    finally:
        client.close()

async def insert_sample_data(db):
    """Insert sample data for testing"""
    try:
        # Sample users
        sample_users = [
            {
                'email': 'john.doe@example.com',
                'password': 'password123',
                'name': 'John Doe',
                'skills': ['Python', 'FastAPI', 'MongoDB'],
                'role': 'developer',
                'created_at': '2024-01-15T10:30:00Z',
                'updated_at': '2024-01-15T10:30:00Z'
            },
            {
                'email': 'jane.smith@example.com',
                'password': 'password456',
                'name': 'Jane Smith',
                'skills': ['React', 'Node.js', 'JavaScript'],
                'role': 'frontend_developer',
                'created_at': '2024-01-20T14:45:00Z',
                'updated_at': '2024-01-20T14:45:00Z'
            }
        ]
        
        # Insert users if they don't exist
        for user in sample_users:
            existing_user = await db.users.find_one({'email': user['email']})
            if not existing_user:
                await db.users.insert_one(user)
                logger.info(f"✅ Inserted sample user: {user['email']}")
        
        # Sample jobs
        sample_jobs = [
            {
                'title': 'Senior Python Developer',
                'company': 'Tech Solutions Inc',
                'location': 'San Francisco, CA',
                'description': 'We are looking for a Senior Python Developer to join our team...',
                'requirements': ['5+ years of Python experience', 'Experience with FastAPI'],
                'skills': ['Python', 'FastAPI', 'MongoDB', 'Docker'],
                'created_at': '2024-01-15T10:30:00Z',
                'updated_at': '2024-01-15T10:30:00Z'
            },
            {
                'title': 'Full Stack Developer',
                'company': 'StartupXYZ',
                'location': 'New York, NY',
                'description': 'Join our growing startup as a Full Stack Developer...',
                'requirements': ['3+ years of full-stack development', 'Proficiency in React'],
                'skills': ['React', 'Node.js', 'JavaScript', 'PostgreSQL'],
                'created_at': '2024-01-20T14:45:00Z',
                'updated_at': '2024-01-20T14:45:00Z'
            }
        ]
        
        # Insert jobs if they don't exist
        for job in sample_jobs:
            existing_job = await db.jobs.find_one({'title': job['title'], 'company': job['company']})
            if not existing_job:
                await db.jobs.insert_one(job)
                logger.info(f"✅ Inserted sample job: {job['title']} at {job['company']}")
        
        logger.info("✅ Sample data insertion completed!")
        
    except Exception as e:
        logger.warning(f"⚠️  Could not insert sample data: {e}")

if __name__ == "__main__":
    asyncio.run(init_database())
