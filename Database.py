import os
import psycopg2
from dotenv import load_dotenv

# Load environment variables from a local .env file (not committed to GitHub)
load_dotenv()


def connection():
    con = psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "ecommerce"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", ""),
        port=os.getenv("DB_PORT", "5432"),
    )

    if con:
        print(">>>> Connections Established !")
    else:
        print(">>>> Connection failed")

    return con


conn = connection()
