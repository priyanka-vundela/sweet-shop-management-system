import pytest
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from app.main import app
from app.core.database import get_database
from app.core.config import settings

# Test database configuration
TEST_DATABASE_NAME = "sweet_shop_test"

@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture
async def test_db():
    """Create a test database connection"""
    client = AsyncIOMotorClient(settings.mongodb_url)
    db = client[TEST_DATABASE_NAME]
    yield db
    # Clean up after tests
    await client.drop_database(TEST_DATABASE_NAME)
    client.close()

@pytest.fixture
async def client(test_db):
    """Create a test client with database override"""
    app.dependency_overrides[get_database] = lambda: test_db
    
    from httpx import AsyncClient
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac
    
    app.dependency_overrides.clear()

@pytest.fixture
async def test_user(test_db):
    """Create a test user"""
    from app.services.user_service import UserService
    from app.schemas.user import UserCreate
    
    user_service = UserService(test_db)
    user_data = UserCreate(
        username="testuser",
        email="test@example.com",
        password="testpassword"
    )
    user = await user_service.create_user(user_data)
    return user

@pytest.fixture
async def test_admin_user(test_db):
    """Create a test admin user"""
    from app.services.user_service import UserService
    from app.schemas.user import UserCreate
    
    user_service = UserService(test_db)
    user_data = UserCreate(
        username="admin",
        email="admin@example.com",
        password="adminpassword"
    )
    user = await user_service.create_user(user_data)
    # Make user admin
    user.is_admin = True
    await test_db.users.update_one(
        {"_id": user.id},
        {"$set": {"is_admin": True}}
    )
    return user

@pytest.fixture
async def auth_headers(client, test_user):
    """Get authentication headers for test user"""
    response = await client.post(
        "/api/auth/login",
        data={"username": test_user.username, "password": "testpassword"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
async def admin_auth_headers(client, test_admin_user):
    """Get authentication headers for admin user"""
    response = await client.post(
        "/api/auth/login",
        data={"username": test_admin_user.username, "password": "adminpassword"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
