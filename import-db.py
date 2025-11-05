import os
from dotenv import load_dotenv
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi

# Load environment variables from .env file
load_dotenv()

def main():
    db_user = os.getenv("DB_USER")
    db_pwd = os.getenv("DB_PWD")
    atlas_host = os.getenv("ATLAS_HOST")
    cluster_name = os.getenv("CLUSTER_NAME")

    uri = f"mongodb+srv://{db_user}:{db_pwd}@{atlas_host}/?appName={cluster_name}"
    print(f"Using Atlas URI {uri}")

    # Create a new client and connect to the server
    client = MongoClient(uri, server_api=ServerApi('1'))

    # Send a ping to confirm a successful connection
    try:
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")
    except Exception as e:
        print(e)

# Example usage:
if __name__ == "__main__":
    main()