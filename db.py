from pymongo import MongoClient

def get_db():
    client = MongoClient("mongodb://localhost:27017/")  # adjust if using Atlas
    db = client["billing_system"]
    return db
