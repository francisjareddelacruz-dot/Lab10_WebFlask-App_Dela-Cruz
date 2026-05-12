# Before running this:
# 1. Start the app (python app.py)
# 2. Go to http://127.0.0.1:5001/register and create an account
# 3. CHANGE THE EMAIL BELOW to your registered email.

from app import app, db, User

# CRITICAL: Change this to the email you just registered!
YOUR_REGISTERED_EMAIL = 'francis@tup.edu.ph' # <--- CHANGE THIS

with app.app_context():
    # Find the specific user
    user = User.query.filter_by(email=YOUR_REGISTERED_EMAIL).first()
    
    if user:
        # Upgrade their role from 'viewer' to 'admin'
        user.role = 'admin'
        db.session.commit()
        print(f"Success! {user.email} has been promoted to Administrator.")
        print("Now, go to /students in your browser to see the [Delete] options.")
    else:
        print(f"Error: User with email '{francis@tup.edu.ph}' not found.")
        print("Please ensure you have registered this user in the browser first.")