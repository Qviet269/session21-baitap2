from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError, ExpiredSignatureError

SECRET_KEY = "my-secret-key"

ALGORITHM = "HS256"

def create_access_token(data: dict, expires_minutes: int) -> str:
    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)

    payload["exp"] = expire

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return token

def decode_access_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        return payload
    except ExpiredSignatureError:
        raise Exception("Token da het han")
    except JWTError:
        raise Exception("Token khong hop le")

token = create_access_token(
    data={
        "sub": "student01@gmail.com",
        "user_id": 1,
        "role": "student"
    },
    expires_minutes=30
)

print (token)
print (decode_access_token(token))

"""
1. Ba phần của JWT: Header, Payload, Signature.
2. Payload có được mã hóa không? Không. Payload có thể đọc được, nên không chứa mật khẩu hay dữ liệu bí mật.
3. Signature có vai trò gì? Xác thực Token và phát hiện Token bị thay đổi.
4. Nếu tự sửa role trong Payload? Signature không khớp → Token không hợp lệ → Server từ chối.
"""