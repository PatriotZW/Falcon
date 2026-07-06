from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository

class CustomerService:

    def __init__(self, repo: CustomerRepository):
        self.repo = repo

    def create_customer(self, name: str, email: str, phone: str = None):
        
        # Business rule: email must be unique
        existing = self.repo.get_by_email(email)
        if existing:
            raise ValueError("Customer with this email already exists")

        customer = Customer(
            name=name,
            email=email,
            phone=phone
        )

        return self.repo.create(customer)