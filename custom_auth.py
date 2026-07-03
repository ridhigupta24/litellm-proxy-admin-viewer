import jwt
from fastapi import Request
from litellm.proxy._types import UserAPIKeyAuth
from datetime import datetime

SECRET_KEY = "my-local-secret-key-for-litellm-testing-123"

async def user_api_key_auth(request: Request, api_key: str) -> UserAPIKeyAuth:
    
    if api_key.startswith("Bearer "):
        api_key = api_key[7:]

    
    if api_key == "sk-1234":
        return UserAPIKeyAuth(api_key=api_key)

    # verify as JWT
    try:
        payload = jwt.decode(
            api_key,
            SECRET_KEY,
            algorithms=["HS256"]
        )

        # Extract user info from token claims
        user_id = payload.get("sub", "unknown")
        roles = payload.get("roles", [])
        exp = payload.get("exp")

        # Check expiry manually 
        if exp and datetime.utcnow().timestamp() > exp:
            raise Exception("Token has expired")

        print(f" JWT Auth successful — user: {user_id}, roles: {roles}")

        return UserAPIKeyAuth(
            api_key=api_key,
            user_id=user_id,
        )

    except jwt.ExpiredSignatureError:
        raise Exception("JWT token has expired")

    except jwt.InvalidTokenError as e:
        raise Exception(f"Invalid JWT token: {str(e)}")

    except Exception as e:
        raise Exception(f"Authentication failed: {str(e)}")