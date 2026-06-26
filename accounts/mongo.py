from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["signup_login_db"]

profiles_collection = db["profiles"]