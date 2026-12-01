from app.core.security import hash_password, verify_password

def test_password_hash_and_verify():
    hashed = hash_password("Senha@123")
    assert hashed != "Senha@123"
    assert verify_password("Senha@123", hashed)
    assert not verify_password("errada", hashed)
