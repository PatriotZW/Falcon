from pydantic import BaseModel, ConfigDict, EmailStr


class CustomerCreate(BaseModel):
    """
    Schema used when creating a new customer.
    Contains only fields the client is allowed to provide.
    """

    name: str
    email: EmailStr
    phone: str | None = None

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class CustomerResponse(BaseModel):
    """
    Schema returned to the client after a successful operation.
    Contains only fields we choose to expose.
    """

    id: int
    name: str
    email: EmailStr
    phone: str | None = None

    model_config = ConfigDict(
        from_attributes=True,
    )