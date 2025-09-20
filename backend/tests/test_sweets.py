import pytest
from httpx import AsyncClient

class TestSweets:
    """Test sweets management endpoints"""
    
    async def test_create_sweet_success(self, client: AsyncClient, admin_auth_headers):
        """Test successful sweet creation by admin"""
        sweet_data = {
            "name": "Chocolate Bar",
            "category": "Chocolate",
            "price": 2.50,
            "quantity": 100,
            "description": "Delicious milk chocolate bar"
        }
        
        response = await client.post(
            "/api/sweets",
            json=sweet_data,
            headers=admin_auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == sweet_data["name"]
        assert data["category"] == sweet_data["category"]
        assert data["price"] == sweet_data["price"]
        assert data["quantity"] == sweet_data["quantity"]
        assert data["description"] == sweet_data["description"]
        assert "id" in data
        assert "created_at" in data

    async def test_create_sweet_unauthorized(self, client: AsyncClient, auth_headers):
        """Test sweet creation by non-admin user"""
        sweet_data = {
            "name": "Chocolate Bar",
            "category": "Chocolate",
            "price": 2.50,
            "quantity": 100
        }
        
        response = await client.post(
            "/api/sweets",
            json=sweet_data,
            headers=auth_headers
        )
        
        assert response.status_code == 403
        assert "Not enough permissions" in response.json()["detail"]

    async def test_create_sweet_no_auth(self, client: AsyncClient):
        """Test sweet creation without authentication"""
        sweet_data = {
            "name": "Chocolate Bar",
            "category": "Chocolate",
            "price": 2.50,
            "quantity": 100
        }
        
        response = await client.post("/api/sweets", json=sweet_data)
        
        assert response.status_code == 401

    async def test_get_sweets_success(self, client: AsyncClient, auth_headers):
        """Test getting all sweets"""
        response = await client.get("/api/sweets", headers=auth_headers)
        
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    async def test_get_sweets_no_auth(self, client: AsyncClient):
        """Test getting sweets without authentication"""
        response = await client.get("/api/sweets")
        
        assert response.status_code == 401

    async def test_search_sweets_by_name(self, client: AsyncClient, auth_headers, test_db):
        """Test searching sweets by name"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Chocolate Bar",
            category="Chocolate",
            price=2.50,
            quantity=100
        )
        await sweet_service.create_sweet(sweet_data)
        
        # Search for it
        response = await client.get(
            "/api/sweets/search?name=Chocolate",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1
        assert "Chocolate" in data[0]["name"]

    async def test_search_sweets_by_category(self, client: AsyncClient, auth_headers, test_db):
        """Test searching sweets by category"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Gummy Bears",
            category="Gummies",
            price=1.50,
            quantity=50
        )
        await sweet_service.create_sweet(sweet_data)
        
        # Search for it
        response = await client.get(
            "/api/sweets/search?category=Gummies",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1
        assert data[0]["category"] == "Gummies"

    async def test_search_sweets_by_price_range(self, client: AsyncClient, auth_headers, test_db):
        """Test searching sweets by price range"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Expensive Chocolate",
            category="Chocolate",
            price=5.00,
            quantity=10
        )
        await sweet_service.create_sweet(sweet_data)
        
        # Search for it
        response = await client.get(
            "/api/sweets/search?min_price=4.0&max_price=6.0",
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1
        assert 4.0 <= data[0]["price"] <= 6.0

    async def test_update_sweet_success(self, client: AsyncClient, admin_auth_headers, test_db):
        """Test successful sweet update by admin"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Original Name",
            category="Chocolate",
            price=2.50,
            quantity=100
        )
        created_sweet = await sweet_service.create_sweet(sweet_data)
        
        # Update it
        update_data = {
            "name": "Updated Name",
            "price": 3.00
        }
        
        response = await client.put(
            f"/api/sweets/{created_sweet.id}",
            json=update_data,
            headers=admin_auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Name"
        assert data["price"] == 3.00
        assert data["category"] == "Chocolate"  # Should remain unchanged

    async def test_delete_sweet_success(self, client: AsyncClient, admin_auth_headers, test_db):
        """Test successful sweet deletion by admin"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="To Be Deleted",
            category="Chocolate",
            price=2.50,
            quantity=100
        )
        created_sweet = await sweet_service.create_sweet(sweet_data)
        
        # Delete it
        response = await client.delete(
            f"/api/sweets/{created_sweet.id}",
            headers=admin_auth_headers
        )
        
        assert response.status_code == 200
        assert "deleted successfully" in response.json()["message"]

    async def test_purchase_sweet_success(self, client: AsyncClient, auth_headers, test_db):
        """Test successful sweet purchase"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Purchase Test",
            category="Chocolate",
            price=2.50,
            quantity=100
        )
        created_sweet = await sweet_service.create_sweet(sweet_data)
        
        # Purchase some
        purchase_data = {"quantity": 5}
        
        response = await client.post(
            f"/api/sweets/{created_sweet.id}/purchase",
            json=purchase_data,
            headers=auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["quantity"] == 95  # 100 - 5

    async def test_purchase_sweet_insufficient_quantity(self, client: AsyncClient, auth_headers, test_db):
        """Test purchase with insufficient quantity"""
        # First create a sweet with low quantity
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Low Stock",
            category="Chocolate",
            price=2.50,
            quantity=5
        )
        created_sweet = await sweet_service.create_sweet(sweet_data)
        
        # Try to purchase more than available
        purchase_data = {"quantity": 10}
        
        response = await client.post(
            f"/api/sweets/{created_sweet.id}/purchase",
            json=purchase_data,
            headers=auth_headers
        )
        
        assert response.status_code == 400
        assert "Insufficient quantity" in response.json()["detail"]

    async def test_restock_sweet_success(self, client: AsyncClient, admin_auth_headers, test_db):
        """Test successful sweet restock by admin"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Restock Test",
            category="Chocolate",
            price=2.50,
            quantity=100
        )
        created_sweet = await sweet_service.create_sweet(sweet_data)
        
        # Restock it
        restock_data = {"quantity": 50}
        
        response = await client.post(
            f"/api/sweets/{created_sweet.id}/restock",
            json=restock_data,
            headers=admin_auth_headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["quantity"] == 150  # 100 + 50

    async def test_restock_sweet_unauthorized(self, client: AsyncClient, auth_headers, test_db):
        """Test restock by non-admin user"""
        # First create a sweet
        from app.services.sweet_service import SweetService
        from app.schemas.sweet import SweetCreate
        
        sweet_service = SweetService(test_db)
        sweet_data = SweetCreate(
            name="Restock Test",
            category="Chocolate",
            price=2.50,
            quantity=100
        )
        created_sweet = await sweet_service.create_sweet(sweet_data)
        
        # Try to restock as non-admin
        restock_data = {"quantity": 50}
        
        response = await client.post(
            f"/api/sweets/{created_sweet.id}/restock",
            json=restock_data,
            headers=auth_headers
        )
        
        assert response.status_code == 403
        assert "Not enough permissions" in response.json()["detail"]
