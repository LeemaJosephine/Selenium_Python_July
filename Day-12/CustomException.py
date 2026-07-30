class LoginFailedException(Exception):
    pass

username="Admin"
password="Admin123"

if password != username:
    raise LoginFailedException("Login failed.")

print("Login successful.")