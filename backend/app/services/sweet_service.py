from typing import List, Optional
from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.sweet import Sweet
from app.schemas.sweet import SweetCreate, SweetUpdate, SweetSearch
from bson import ObjectId
from datetime import datetime


class SweetService:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.collection = db.sweets

    async def create_sweet(self, sweet: SweetCreate) -> Sweet:
        """Create a new sweet"""
        sweet_dict = sweet.dict()
        sweet_dict["created_at"] = datetime.utcnow()
        sweet_dict["updated_at"] = datetime.utcnow()
        
        result = await self.collection.insert_one(sweet_dict)
        sweet_dict["id"] = result.inserted_id
        return Sweet(**sweet_dict)

    async def get_sweet_by_id(self, sweet_id: str) -> Optional[Sweet]:
        """Get sweet by ID"""
        sweet_data = await self.collection.find_one({"_id": ObjectId(sweet_id)})
        if sweet_data:
            return Sweet(**sweet_data)
        return None

    async def get_all_sweets(self) -> List[Sweet]:
        """Get all sweets"""
        sweets = []
        async for sweet_data in self.collection.find():
            sweets.append(Sweet(**sweet_data))
        return sweets

    async def search_sweets(self, search_params: SweetSearch) -> List[Sweet]:
        """Search sweets based on criteria"""
        query = {}
        
        if search_params.name:
            query["name"] = {"$regex": search_params.name, "$options": "i"}
        
        if search_params.category:
            query["category"] = {"$regex": search_params.category, "$options": "i"}
        
        if search_params.min_price is not None or search_params.max_price is not None:
            price_query = {}
            if search_params.min_price is not None:
                price_query["$gte"] = search_params.min_price
            if search_params.max_price is not None:
                price_query["$lte"] = search_params.max_price
            query["price"] = price_query

        sweets = []
        async for sweet_data in self.collection.find(query):
            sweets.append(Sweet(**sweet_data))
        return sweets

    async def update_sweet(self, sweet_id: str, sweet_update: SweetUpdate) -> Optional[Sweet]:
        """Update a sweet"""
        update_data = {k: v for k, v in sweet_update.dict().items() if v is not None}
        if not update_data:
            return await self.get_sweet_by_id(sweet_id)
        
        update_data["updated_at"] = datetime.utcnow()
        
        result = await self.collection.update_one(
            {"_id": ObjectId(sweet_id)},
            {"$set": update_data}
        )
        
        if result.modified_count:
            return await self.get_sweet_by_id(sweet_id)
        return None

    async def delete_sweet(self, sweet_id: str) -> bool:
        """Delete a sweet"""
        result = await self.collection.delete_one({"_id": ObjectId(sweet_id)})
        return result.deleted_count > 0

    async def purchase_sweet(self, sweet_id: str, quantity: int) -> Optional[Sweet]:
        """Purchase a sweet (decrease quantity)"""
        sweet = await self.get_sweet_by_id(sweet_id)
        if not sweet:
            return None
        
        if sweet.quantity < quantity:
            raise ValueError("Insufficient quantity in stock")
        
        new_quantity = sweet.quantity - quantity
        result = await self.collection.update_one(
            {"_id": ObjectId(sweet_id)},
            {"$set": {"quantity": new_quantity, "updated_at": datetime.utcnow()}}
        )
        
        if result.modified_count:
            return await self.get_sweet_by_id(sweet_id)
        return None

    async def restock_sweet(self, sweet_id: str, quantity: int) -> Optional[Sweet]:
        """Restock a sweet (increase quantity)"""
        sweet = await self.get_sweet_by_id(sweet_id)
        if not sweet:
            return None
        
        new_quantity = sweet.quantity + quantity
        result = await self.collection.update_one(
            {"_id": ObjectId(sweet_id)},
            {"$set": {"quantity": new_quantity, "updated_at": datetime.utcnow()}}
        )
        
        if result.modified_count:
            return await self.get_sweet_by_id(sweet_id)
        return None
