from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-development-key"  # Classroom demo only; never use a real secret in public code.

# Beginner-friendly in-memory storage. Registrations reset when the app stops.
students = []
next_id = 1


@app.route("/")
def home():
    """Show the registration form and current student count."""
    return render_template("index.html", student_count=len(students))


@app.route("/register", methods=["POST"])
def register():
    """Validate and save a registration submitted from the form."""
    global next_id

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()

    if not name or not email or not course:
        flash("Please complete all fields before submitting.", "error")
        return redirect(url_for("home"))

    if "@" not in email or "." not in email.split("@")[-1]:
        flash("Please enter a valid email address.", "error")
        return redirect(url_for("home"))

    # Avoid adding the same email more than once (case-insensitive).
    if any(student["email"].lower() == email.lower() for student in students):
        flash("This email is already registered.", "error")
        return redirect(url_for("home"))

    students.append({
        "id": next_id,
        "name": name,
        "email": email,
        "course": course
    })
    next_id += 1

    flash("Registration successful!", "success")
    return redirect(url_for("students_list"))


@app.route("/students")
def students_list():
    """Display all registrations."""
    return render_template("students.html", students=students)


@app.route("/about")
def about():
    """Explain the purpose of this mini project."""
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
