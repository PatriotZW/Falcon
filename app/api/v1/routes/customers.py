from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db.session import SessionLocal
from app.services.customer_service import CustomerService
from app.repositories.customer_repository import CustomerRepository

router = APIRouter(prefix="/customers", tags=["Customers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/")
def create_customer(name: str, email: str, phone: str = None, db: Session = Depends(get_db)):
    
    repo = CustomerRepository(db)
    service = CustomerService(repo)

    customer = service.create_customer(name, email, phone)

    return {
        "id": customer.id,
        "name": customer.name,
        "email": customer.email
    }

