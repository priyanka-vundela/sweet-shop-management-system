from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from app.models.sweet import Sweet
from app.schemas.sweet import SweetCreate, SweetUpdate, SweetSearch


class SweetService:
    def __init__(self, db: Session):
        self.db = db

    def create_sweet(self, sweet: SweetCreate) -> Sweet:
        """Create a new sweet"""
        db_sweet = Sweet(
            name=sweet.name,
            category=sweet.category,
            price=sweet.price,
            quantity=sweet.quantity,
            description=sweet.description
        )
        
        self.db.add(db_sweet)
        self.db.commit()
        self.db.refresh(db_sweet)
        return db_sweet

    def get_sweet_by_id(self, sweet_id: int) -> Optional[Sweet]:
        """Get sweet by ID"""
        return self.db.query(Sweet).filter(Sweet.id == sweet_id).first()

    def get_all_sweets(self) -> List[Sweet]:
        """Get all sweets"""
        return self.db.query(Sweet).all()

    def search_sweets(self, search_params: SweetSearch) -> List[Sweet]:
        """Search sweets based on criteria"""
        query = self.db.query(Sweet)
        
        if search_params.name:
            query = query.filter(Sweet.name.ilike(f"%{search_params.name}%"))
        
        if search_params.category:
            query = query.filter(Sweet.category.ilike(f"%{search_params.category}%"))
        
        if search_params.min_price is not None:
            query = query.filter(Sweet.price >= search_params.min_price)
        
        if search_params.max_price is not None:
            query = query.filter(Sweet.price <= search_params.max_price)

        return query.all()

    def update_sweet(self, sweet_id: int, sweet_update: SweetUpdate) -> Optional[Sweet]:
        """Update a sweet"""
        sweet = self.get_sweet_by_id(sweet_id)
        if not sweet:
            return None
        
        update_data = sweet_update.model_dump(exclude_unset=True)
        if not update_data:
            return sweet
        
        for field, value in update_data.items():
            setattr(sweet, field, value)
        
        self.db.commit()
        self.db.refresh(sweet)
        return sweet

    def delete_sweet(self, sweet_id: int) -> bool:
        """Delete a sweet"""
        sweet = self.get_sweet_by_id(sweet_id)
        if not sweet:
            return False
        
        self.db.delete(sweet)
        self.db.commit()
        return True

    def purchase_sweet(self, sweet_id: int, quantity: int) -> Optional[Sweet]:
        """Purchase a sweet (decrease quantity)"""
        sweet = self.get_sweet_by_id(sweet_id)
        if not sweet:
            return None
        
        if sweet.quantity < quantity:
            raise ValueError("Insufficient quantity in stock")
        
        sweet.quantity -= quantity
        self.db.commit()
        self.db.refresh(sweet)
        return sweet

    def restock_sweet(self, sweet_id: int, quantity: int) -> Optional[Sweet]:
        """Restock a sweet (increase quantity)"""
        sweet = self.get_sweet_by_id(sweet_id)
        if not sweet:
            return None
        
        sweet.quantity += quantity
        self.db.commit()
        self.db.refresh(sweet)
        return sweet
