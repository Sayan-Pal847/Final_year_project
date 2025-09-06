"""
Test MongoDB connection and setup
"""
import asyncio
import sys
import os

# Add the app directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.db.init_db import init_database

async def test_mongo():
    """Test MongoDB connection and setup"""
    print("🔍 Testing MongoDB connection...")
    try:
        await init_database()
        print("✅ MongoDB setup completed successfully!")
        return True
    except Exception as e:
        print(f"❌ MongoDB setup failed: {e}")
        print("\n💡 Solutions:")
        print("1. Install MongoDB locally: https://www.mongodb.com/try/download/community")
        print("2. Use MongoDB Atlas (cloud): https://www.mongodb.com/atlas")
        print("3. Use Docker: docker run -d -p 27017:27017 --name mongodb mongo:latest")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_mongo())
    sys.exit(0 if success else 1)

