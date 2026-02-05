from flask import Flask, render_template, request, redirect, session
from db_config import get_connection
import hashlib

app = Flask(__name__)
app.secret_key = "secret123"

# UNIQUE FEATURE: Generate a digital fingerprint for the record
def generate_hash(name, email, course):
    data_block = f"{name}-{email}-{course}"
    return hashlib.sha256(data_block.encode()).hexdigest()

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cursor.fetchone()
        conn.close()
        if user:
            session["user"] = username
            return redirect("/dashboard")
        return "Invalid Login"
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True) # Important: returns rows as dictionaries
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    
    # UNIQUE FEATURE: Check if data has been tampered with
    for s in students:
        if s.get('verification_hash') == 'legacy_record':
            s['is_valid'] = "New" # For records added before the update
        else:
            current_check = generate_hash(s['name'], s['email'], s['course'])
            s['is_valid'] = (current_check == s['verification_hash'])
        
    conn.close()
    return render_template("dashboard.html", students=students)

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if "user" not in session: return redirect("/")
    
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        course = request.form["course"]
        skills = request.form["skills"] # From new form field
        
        # Create the hash before saving
        v_hash = generate_hash(name, email, course)

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO students (name, email, course, skills, verification_hash) VALUES (%s, %s, %s, %s, %s)",
            (name, email, course, skills, v_hash)
        )
        conn.commit()
        conn.close()
        return redirect("/dashboard")

    return render_template("add_student.html")
# DELETE STUDENT
@app.route("/delete/<int:id>")
def delete_student(id):
    if "user" not in session: return redirect("/")
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return redirect("/dashboard")

# EDIT STUDENT (GET to show form, POST to update)
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    if "user" not in session: return redirect("/")
    
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        course = request.form["course"]
        skills = request.form["skills"]
        
        # IMPORTANT: Recalculate hash because data changed
        new_hash = generate_hash(name, email, course)
        
        cursor.execute("""
            UPDATE students 
            SET name=%s, email=%s, course=%s, skills=%s, verification_hash=%s 
            WHERE id=%s
        """, (name, email, course, skills, new_hash, id))
        conn.commit()
        conn.close()
        return redirect("/dashboard")
    
    # Get current student data to fill the form
    cursor.execute("SELECT * FROM students WHERE id=%s", (id,))
    student = cursor.fetchone()
    conn.close()
    return render_template("edit_student.html", student=student)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)




