import bcrypt
import pyotp

def hash_password(password):
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt).decode()

def verify_password(password, hashed_password):
    return bcrypt.checkpw(
        password.encode(),
        hashed_password.encode()
    )

def generate_2fa_secret():
    return pyotp.random_base32()

def verify_2fa(secret, otp):
    totp = pyotp.TOTP(secret)
    return totp.verify(otp)