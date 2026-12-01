import pytest
from pydantic import ValidationError
from app.schemas.auth import RegisterRequest

def test_register_rejects_short_password():
    with pytest.raises(ValidationError):
        RegisterRequest(name="Ana", email="ana@email.com", password="123")

def test_register_accepts_valid_data():
    data = RegisterRequest(name="Ana", email="ANA@email.com", password="123456", role="ADOPTER")
    assert data.email == "ana@email.com"
