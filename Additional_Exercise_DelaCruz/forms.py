from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import InputRequired, Email, Length

class RegisterForm(FlaskForm):
    # Task 12: Length(max=50) | Task 14: description | Task 15: default
    email = StringField('Email', 
                        default="student@tup.edu.ph",
                        description="Please enter your TUP email address",
                        validators=[InputRequired(), Email(), Length(max=50)])
    password = PasswordField('Password', validators=[InputRequired(), Length(min=4)])
    submit = SubmitField('Register')

class LoginForm(FlaskForm):
    email = StringField('Email', 
                        validators=[InputRequired(), Email(), Length(max=50)])
    password = PasswordField('Password', validators=[InputRequired()])
    submit = SubmitField('Login')