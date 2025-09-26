from flask import Flask, flash, redirect,render_template, request
import mysql.connector

app = Flask(__name__)
app.secret_key = "test_123"

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          
        password="root",         
        database="pest_control"
    )

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        contact = request.form.get("contact")
        services = request.form.getlist("service[]")   # multiple checkbox values
        description = request.form.get("description")

        # Convert services list to comma-separated string
        services_str = ", ".join(services)

        # Insert into DB
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            query = "INSERT INTO inquiries (name, contact, services, description) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (name, contact, services_str, description))
            conn.commit()
            cursor.close()
            conn.close()
            flash(" Your inquiry has been submitted successfully!", "success")
        except Exception as e:
            flash(f" Error: {e}", "danger")

        return redirect("/")

    return render_template("index.html")

@app.route("/aboutus")
def aboutus():
    return render_template('aboutus.html')

@app.route("/antitermitepiping")
def antitermitepiping():
    return render_template('antitermitepiping.html')

@app.route("/ants")
def ants():
    return render_template('ants.html')

@app.route("/bedbug")
def bedbug():
    return render_template('bedbug.html')

@app.route("/cockroach")
def cockroach():
    return render_template('cockroach.html')

@app.route("/contactus")
def contactus():
    return render_template('contactus.html')

@app.route("/general")
def general():
    return render_template('general.html')

@app.route("/insect")
def insect():
    return render_template('insect.html')

@app.route("/mosquito")
def mosquito():
    return render_template('mosquito.html')

@app.route("/services")
def services():
    return render_template('services.html')

@app.route("/termite")
def termite():
    return render_template('termite.html')


# run the app
if __name__ == "__main__":
    app.run(debug=True)
