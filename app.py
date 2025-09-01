# Import the password_generator function from password_app.py
from password_app import password_generator

# Import Flask and related functions to build the web app
from flask import Flask, render_template, request, redirect, url_for


# Create the Flask app object
app = Flask(__name__)


# This is the home page route. When you visit '/', it shows the welcome page.
@app.route("/")
def index():
    # Renders the index.html template
    return render_template("index.html")


# This route shows the form where the user can choose the password length.
@app.route("/form", methods=["GET", "POST"])
def form():
    # Get the length from the form if submitted, otherwise None
    length = request.form.get("length", type=int)
    # Render the form.html template
    return render_template("form.html", length=length)


# This route handles the result page, where the generated password is shown.
@app.route("/result", methods=["GET", "POST"])
def result():
    # Only handle POST requests (form submissions)
    if request.method == "POST":
        # Get the length from the form
        length = request.form.get("length", type=int)
        # Generate the password using the password_generator function
        password = password_generator(length)
        # Show the result.html template with the generated password
        return render_template("result.html", password=password)
    # If not a POST request, redirect to the form page
    return redirect(url_for("form"))


# This runs the Flask app if you run this file directly
if __name__ == "__main__":
    app.run(debug=True)
