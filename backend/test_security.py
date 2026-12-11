from uuid import uuid4

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token
)


password = "TemporaryTestPassword123!"

hashed = hash_password(password)

assert hashed != password
print("PASS: Password securely hashed")

assert hashed.startswith("$argon2id$")
print("PASS: Argon2id algorithm verified")

assert verify_password(password, hashed)
print("PASS: Correct password accepted")

assert not verify_password("WrongPassword", hashed)
print("PASS: Incorrect password rejected")

user_id = uuid4()

token = create_access_token(user_id)
print("PASS: JWT access token generated")

assert decode_access_token(token) == user_id
print("PASS: JWT access token verified")

assert decode_access_token("invalid-token") is None
print("PASS: Invalid token rejected")

parts = token.split(".")
parts[2] = ("A" if parts[2][0] != "A" else "B") + parts[2][1:]
tampered_token = ".".join(parts)

assert decode_access_token(tampered_token) is None
print("PASS: Modified token rejected")

print("\nAll security smoke tests passed.")
