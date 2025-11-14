from pymongo import MongoClient
import os

MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017")

client = MongoClient(MONGO_URI)
db = client["observability"]

logs_collection = db["logs"]
metrics_collection = db["metrics"]

