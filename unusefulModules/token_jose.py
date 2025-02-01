from jose import jwt
import datetime

# Secret key for signing
secret_key = "mysecretkey"

Payload={
    "name":"Daniel",
    "expiration_time":"15min"
}
# JSON Web Token
token=jwt.encode(Payload,secret_key,"HS256")

print("here starts the code")
print(token)

decodePay=jwt.decode(token,secret_key,"HS256")
print("This is the decoded part")
print(decodePay)
print(decodePay["name"])