import os
from dotenv import load_dotenv, find_dotenv
from pinecone import Pinecone

load_dotenv(find_dotenv(), override=True)
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

print("pinecone ready: ", pc)
