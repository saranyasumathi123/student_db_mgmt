import mysql.connector

# Manual connection setup
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="student_project_db"
    )
    cursor = conn.cursor()

    print("Checking database...")
    
    # Add skills column
    try:
        cursor.execute("ALTER TABLE students ADD COLUMN skills VARCHAR(255) AFTER course")
        print("✅ Added 'skills' column.")
    except Exception as e:
        print(f"ℹ️ Skills column: {e}")

    # Add hash column
    try:
        cursor.execute("ALTER TABLE students ADD COLUMN verification_hash VARCHAR(64) AFTER skills")
        print("✅ Added 'verification_hash' column.")
    except Exception as e:
        print(f"ℹ️ Hash column: {e}")

    conn.commit()
    cursor.close()
    conn.close()
    print("\n🚀 Database is now ready for the EduChain project!")

except Exception as err:
    print(f"❌ Error: {err}")