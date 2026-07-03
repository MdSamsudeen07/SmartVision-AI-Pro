from cloud.sync_service import sync_attendance_to_cloud

print("\nTesting MongoDB Insert...")

sync_attendance_to_cloud(
    student_id=1,
    date="2026-06-03",
    time="10:00:00",
    status="Present"
)