from app import app, db, Student

with app.app_context():
    s1 = Student(full_name="Prince AC Rivera", email="prince@tup.edu.ph")
    s2 = Student(full_name="Marv Andrew Inocencio", email="aira@tup.edu.ph")
    db.session.add_all([s1, s2])
    db.session.commit()
    print("Students added! Refresh the Student Directory page.")