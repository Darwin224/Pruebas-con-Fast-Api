# import psycopg2
# from dotenv import load_dotenv
# import os

# # Load environment variables from .env
# load_dotenv()

# def obtener_base():
# # Fetch variables
#     USER = os.getenv("user")
#     PASSWORD = os.getenv("password")
#     HOST = os.getenv("host")
#     PORT = os.getenv("port")
#     DBNAME = os.getenv("dbname")

# # Connect to the database
#     try:
#         connection = psycopg2.connect(
#             user=USER,
#             password=PASSWORD,
#             host=HOST,
#             port=PORT,
#             dbname=DBNAME
#         )
#         print("Connection successful!")
    
#     # Create a cursor to execute SQL queries
#         cursor = connection.cursor()
    
#     # Example query
#         cursor.execute("SELECT NOW();")
#         result = cursor.fetchone()
#         print("Current Time:", result)

#         # Close the cursor and connection
#         cursor.close()
#         connection.close()
#         print("Connection closed.")
#         return result
#     except Exception as e:
#         a=f"Failed to connect: {e}"
#         return a

from supabase import create_client, Client
import os
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase: Client = create_client(url, key)

