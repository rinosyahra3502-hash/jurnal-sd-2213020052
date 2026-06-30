import os
from dotenv import load_dotenv

# Membaca file .env
load_dotenv()

# Mengambil nilai DB_PASSWORD dari environment variable
DB_PASSWORD = os.getenv("DB_PASSWORD")

print("DB_PASSWORD berhasil dimuat.")
print(DB_PASSWORD)