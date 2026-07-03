from pymongo import MongoClient

MONGO_URI = "mongodb+srv://mhmdshams774_db_user:Smartvision%40123@cluster0.ffuicog.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(MONGO_URI)

db = client["smartvision"]

attendance_collection = db["attendance"]

print("\nMongoDB Attendance Records\n")

records = attendance_collection.find()

count = 0

for record in records:

    print(record)

    count += 1

print("\nTotal Records:", count)