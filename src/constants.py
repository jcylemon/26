from os import getenv
from dotenv import load_dotenv

load_dotenv()

SERVER_PORT = int(getenv("SERVER_PORT"))
DB_HOST = getenv("DB_HOST")
DB_PORT = getenv("DB_PORT")
DB_USER = getenv("DB_USER")
DB_PASS = getenv("DB_PASS")
DB_NAME = getenv("DB_NAME")

DB_CONN = (
    f"postgresql+psycopg2://"
    f"{DB_USER}:{DB_PASS}"
    f"@{DB_HOST}:{DB_PORT}"
    f"/{DB_NAME}"
)
