import os
from dotenv import load_dotenv, find_dotenv
from pinecone import Pinecone

load_dotenv(find_dotenv(), override=True)
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))

print("pinecone ready: ", pc)

index_name = "sumonta-pinecone-index"

existing_names = [idx.name for idx in pc.indexes.list()]

if index_name not in existing_names:
    pc.indexes.create(
        name=index_name,
        schema={
            "fields": {
                "embedding": {
                    "type": "dense_vector",
                    "dimension": 1536,
                    "metric": "cosine",
                }
            }
        },
        deployment={
            "deployment_type": "managed",
            "cloud": "aws",
            "region": "us-east-1",
        },
    )

index = pc.index(index_name)

print("....................INDEX IS READY..............")
