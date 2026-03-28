from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["dubbing_db"]

collection = db["files"]