# app.py
from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yoursecretkey'  # Change in production

# --- Form Definition ---
class RegistrationForm(FlaskForm):
    full_name = StringField("Full Name", validators=[DataRequired(message="Full Name is required")])
    email = StringField("Email", validators=[DataRequired(), Email(message="Invalid email")])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6, message="At least 6 characters")])
    confirm_password = PasswordField("Confirm Password", validators=[DataRequired(), EqualTo('password', message="Passwords must match")])
    submit = SubmitField("Register")

# --- Routes ---
@app.route("/", methods=["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash(f"Welcome, {form.full_name.data}!", "success")
        return redirect(url_for("register"))
    return render_template("register.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
