import jwt
import datetime

SECRET_KEY = "my-local-secret-key-for-litellm-testing-123"

payload = {
    "sub": "user-123",           # who the user is
    "name": "Test User",         # just for readability
    "roles": ["basic_user"],     # their role
    "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)  # expires in 2 hours
}

#generate the token
token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

print("Your JWT token:")
print(token)
print()
print("Use it like this:")
print(f'Authorization: Bearer {token}')