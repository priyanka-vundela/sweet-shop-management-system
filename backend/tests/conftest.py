import pytest
import tempfile
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.core.database import get_db, Base
from app.core.config import settings

# Create a temporary SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture
def test_db():
    """Create a test database session"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client(test_db):
    """Create a test client with database override"""
    app.dependency_overrides[get_db] = lambda: test_db
    
    from fastapi.testclient import TestClient
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()

@pytest.fixture
def test_user(test_db):
    """Create a test user"""
    from app.services.user_service import UserService
    from app.schemas.user import UserCreate
    
    user_service = UserService(test_db)
    user_data = UserCreate(
        username="testuser",
        email="test@example.com",
        password="testpassword"
    )
    user = user_service.create_user(user_data)
    return user

@pytest.fixture
def test_admin_user(test_db):
    """Create a test admin user"""
    from app.services.user_service import UserService
    from app.schemas.user import UserCreate
    
    user_service = UserService(test_db)
    user_data = UserCreate(
        username="admin",
        email="admin@example.com",
        password="adminpassword"
    )
    user = user_service.create_user(user_data)
    # Make user admin
    user.is_admin = True
    test_db.commit()
    test_db.refresh(user)
    return user

@pytest.fixture
def auth_headers(client, test_user):
    """Get authentication headers for test user"""
    response = client.post(
        "/api/auth/login",
        data={"username": test_user.username, "password": "testpassword"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def admin_auth_headers(client, test_admin_user):
    """Get authentication headers for admin user"""
    response = client.post(
        "/api/auth/login",
        data={"username": test_admin_user.username, "password": "adminpassword"}
    )
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
