from pymongo import MongoClient
from config import MONGO_URI

client = MongoClient(MONGO_URI)

db = client["smartvision_ai"]

students_collection = db["students"]
attendance_collection = db["attendance"]
security_logs_collection = db["security_logs"]
analytics_collection = db["analytics"]

print("MongoDB Connected Successfully")