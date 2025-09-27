import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session


# Configure application
app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///database.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
def index():
    """Show homepage"""

    return render_template("index.html")


@app.route("/search")
def search():
    """Show menu to search for places"""
    areas = db.execute("SELECT id, name FROM areas ORDER BY name")
    return render_template("search.html", areas=areas)


@app.route("/recommendations")
def recommendations():
    """Show hangout spots based on user input"""

    area_id = request.args.get("area")
    place_type = request.args.get("type")

    # Ensure both an area and type are selected
    if not area_id or not place_type:
        flash("Please select both an area and a type of place")
        return redirect("/search")

    # Query places
    places = db.execute(
        "SELECT * FROM places WHERE area_id = ? AND type = ?",
        area_id,
        place_type
    )

    return render_template("recommendations.html", places=places)



@app.route("/top_picks")
def top_picks():
    """Show top picks"""
    places = db.execute("SELECT * FROM places WHERE is_top_pick = 1")
    return render_template("top_picks.html", places=places)


@app.route("/suggest", methods=["GET", "POST"])
def suggest():
    if request.method == "POST":
        place_name = request.form.get("place_name")
        area = request.form.get("area")
        reason = request.form.get("reason")

        # Insert into the suggestions table
        db.execute(
            "INSERT INTO suggestions (place_name, area, reason) VALUES (?, ?, ?)",
            place_name, area, reason
        )

        # Show thank you page after submission
        return render_template("thank_you.html", place_name=place_name)

    # GET request shows form
    return render_template("suggest.html")

