from fastapi import APIRouter, Depends, HTTPException, status, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import List, Optional
from app.core.database import get_database
from app.models.user import User
from app.models.sweet import Sweet
from app.schemas.sweet import (
    SweetCreate, SweetUpdate, SweetResponse, SweetSearch,
    PurchaseRequest, RestockRequest
)
from app.services.sweet_service import SweetService
from app.api.dependencies import get_current_user, get_current_admin_user

router = APIRouter(prefix="/api/sweets", tags=["sweets"])

@router.post("", response_model=SweetResponse)
async def create_sweet(
    sweet: SweetCreate,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_admin_user)
):
    """Create a new sweet (Admin only)"""
    sweet_service = SweetService(db)
    created_sweet = await sweet_service.create_sweet(sweet)
    return SweetResponse(
        id=str(created_sweet.id),
        name=created_sweet.name,
        category=created_sweet.category,
        price=created_sweet.price,
        quantity=created_sweet.quantity,
        description=created_sweet.description,
        created_at=created_sweet.created_at,
        updated_at=created_sweet.updated_at
    )

@router.get("", response_model=List[SweetResponse])
async def get_sweets(
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_user)
):
    """Get all sweets"""
    sweet_service = SweetService(db)
    sweets = await sweet_service.get_all_sweets()
    return [
        SweetResponse(
            id=str(sweet.id),
            name=sweet.name,
            category=sweet.category,
            price=sweet.price,
            quantity=sweet.quantity,
            description=sweet.description,
            created_at=sweet.created_at,
            updated_at=sweet.updated_at
        )
        for sweet in sweets
    ]

@router.get("/search", response_model=List[SweetResponse])
async def search_sweets(
    name: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_user)
):
    """Search sweets by criteria"""
    sweet_service = SweetService(db)
    search_params = SweetSearch(
        name=name,
        category=category,
        min_price=min_price,
        max_price=max_price
    )
    sweets = await sweet_service.search_sweets(search_params)
    return [
        SweetResponse(
            id=str(sweet.id),
            name=sweet.name,
            category=sweet.category,
            price=sweet.price,
            quantity=sweet.quantity,
            description=sweet.description,
            created_at=sweet.created_at,
            updated_at=sweet.updated_at
        )
        for sweet in sweets
    ]

@router.get("/{sweet_id}", response_model=SweetResponse)
async def get_sweet(
    sweet_id: str,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_user)
):
    """Get a specific sweet by ID"""
    sweet_service = SweetService(db)
    sweet = await sweet_service.get_sweet_by_id(sweet_id)
    if not sweet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sweet not found"
        )
    
    return SweetResponse(
        id=str(sweet.id),
        name=sweet.name,
        category=sweet.category,
        price=sweet.price,
        quantity=sweet.quantity,
        description=sweet.description,
        created_at=sweet.created_at,
        updated_at=sweet.updated_at
    )

@router.put("/{sweet_id}", response_model=SweetResponse)
async def update_sweet(
    sweet_id: str,
    sweet_update: SweetUpdate,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_admin_user)
):
    """Update a sweet (Admin only)"""
    sweet_service = SweetService(db)
    updated_sweet = await sweet_service.update_sweet(sweet_id, sweet_update)
    if not updated_sweet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sweet not found"
        )
    
    return SweetResponse(
        id=str(updated_sweet.id),
        name=updated_sweet.name,
        category=updated_sweet.category,
        price=updated_sweet.price,
        quantity=updated_sweet.quantity,
        description=updated_sweet.description,
        created_at=updated_sweet.created_at,
        updated_at=updated_sweet.updated_at
    )

@router.delete("/{sweet_id}")
async def delete_sweet(
    sweet_id: str,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_admin_user)
):
    """Delete a sweet (Admin only)"""
    sweet_service = SweetService(db)
    deleted = await sweet_service.delete_sweet(sweet_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sweet not found"
        )
    
    return {"message": "Sweet deleted successfully"}

@router.post("/{sweet_id}/purchase", response_model=SweetResponse)
async def purchase_sweet(
    sweet_id: str,
    purchase_request: PurchaseRequest,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_user)
):
    """Purchase a sweet (decrease quantity)"""
    sweet_service = SweetService(db)
    try:
        updated_sweet = await sweet_service.purchase_sweet(sweet_id, purchase_request.quantity)
        if not updated_sweet:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Sweet not found"
            )
        
        return SweetResponse(
            id=str(updated_sweet.id),
            name=updated_sweet.name,
            category=updated_sweet.category,
            price=updated_sweet.price,
            quantity=updated_sweet.quantity,
            description=updated_sweet.description,
            created_at=updated_sweet.created_at,
            updated_at=updated_sweet.updated_at
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@router.post("/{sweet_id}/restock", response_model=SweetResponse)
async def restock_sweet(
    sweet_id: str,
    restock_request: RestockRequest,
    db: AsyncIOMotorDatabase = Depends(get_database),
    current_user: User = Depends(get_current_admin_user)
):
    """Restock a sweet (Admin only)"""
    sweet_service = SweetService(db)
    updated_sweet = await sweet_service.restock_sweet(sweet_id, restock_request.quantity)
    if not updated_sweet:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sweet not found"
        )
    
    return SweetResponse(
        id=str(updated_sweet.id),
        name=updated_sweet.name,
        category=updated_sweet.category,
        price=updated_sweet.price,
        quantity=updated_sweet.quantity,
        description=updated_sweet.description,
        created_at=updated_sweet.created_at,
        updated_at=updated_sweet.updated_at
    )
