from supabase import create_client, Client
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

url: str = os.getenv("SUPABASE_URL")
key: str = os.getenv("SUPABASE_KEY")

if not url or not key:
    raise ValueError("SUPABASE_URL or SUPABASE_KEY is missing. Check your .env file.")


try:
    supabase: Client = create_client(url, key)
except Exception as e:
    print(f"Error creating Supabase client: {e}")

def verify_product_key(product_key):
    response = supabase.table("users").select("*").eq("product_key", product_key).execute()
    return response.data

