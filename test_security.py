from app.auth.security import hash_password
from app.auth.security import verify_password
from app.auth.security import create_access_token

password = "Admin123"

hashed = hash_password(password)

print("Password")
print(password)

print()

print("Hashed")
print(hashed)

print()

print("Verify")
print(verify_password(password, hashed))

print()

token = create_access_token(
    {"sub": "admin"}
)

print("JWT")
print(token)
