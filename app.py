from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    places = []

    if request.method == "POST":

        city = request.form.get("city")

        conn = sqlite3.connect("tourist_places.db")
        cursor = conn.cursor()

        cursor.execute("""
        SELECT name, description, rating, map_link
        FROM places
        WHERE city=?
        """, (city,))

        places = cursor.fetchall()

        conn.close()

    return render_template("index.html", places=places)

if __name__ == "__main__":
    app.run(debug=True)