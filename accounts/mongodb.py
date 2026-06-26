from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["guvi_db"]

profile_collection = db["profiles"]