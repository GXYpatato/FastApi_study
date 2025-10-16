from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
pwd="gxy040720"
pwdHash=pwd_context.hash(pwd)
print(pwdHash)