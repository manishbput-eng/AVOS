from app.core.config import settings

print("DATABASE_URL")
print(settings.DATABASE_URL)

print("\nSECRET_KEY")
print(settings.SECRET_KEY)

print("\nALGORITHM")
print(settings.ALGORITHM)

print("\nTOKEN TIME")
print(settings.ACCESS_TOKEN_EXPIRE_MINUTES)
