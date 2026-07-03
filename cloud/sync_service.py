from pymongo import MongoClient

# ==========================================================
# MONGODB CONFIGURATION
# ==========================================================

MONGO_URI = "mongodb+srv://mhmdshams774_db_user:Smartvision%40123@cluster0.ffuicog.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

print("\n" + "=" * 60)
print("CONNECTING TO MONGODB")
print("=" * 60)

def sync_attendance_to_cloud(
    student_id,
    date,
    time,
    status
):

    if attendance_collection is None:

        print("\nMongoDB Not Available")
        return False

    try:

        data = {

            "student_id": student_id,
            "date": date,
            "time": time,
            "status": status

        }

        result = attendance_collection.insert_one(data)

        print("Upload Successful")
        print(result.inserted_id)

        return True

    except Exception as e:

        print("Upload Failed")
        print(str(e))

        return False