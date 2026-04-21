from dotenv import load_dotenv
import os

load_dotenv()

print("User:", os.getenv("DB_USER"))
print("Password:", os.getenv("DB_PASSWORD"))
print("Host:", os.getenv("DB_HOST"))
print("Port:", os.getenv("DB_PORT"))
print("Database:", os.getenv("DB_NAME"))
print("Version:", os.getenv("DB_VERSION"))
# print("SSL:", os.getenv("DB_SSL"))
# print("SSL Mode:", os.getenv("DB_SSL_MODE"))
# print("SSL Reject Unauthorized:", os.getenv("DB_SSL_REJECT_UNAUTHORIZED"))
# print("SSL Certificate:", os.getenv("DB_SSL_CERTIFICATE"))
# print("SSL Key:", os.getenv("DB_SSL_KEY"))
# print("SSL CA:", os.getenv("DB_SSL_CA"))
# print("SSL CRL:", os.getenv("DB_SSL_CRL"))
# print("SSL CRL Path:", os.getenv("DB_SSL_CRL_PATH"))
# print("SSL CRL Directory:", os.getenv("DB_SSL_CRL_DIR"))
# print("SSL CRL File:", os.getenv("DB_SSL_CRL_FILE"))
