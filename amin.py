from flask import Flask, render_template
from flask import request, redirect

from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"

db = SQLAlchemy(app)

class User(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        nullable=False
    )

    age = db.Column(
        db.Integer
    )

with app.app_context():
    db.create_all()

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        username = request.form["username"]
        age = request.form["age"]

        new_user = User(
            username=username,
            age=age
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect("/")

    users = User.query.all()

    return render_template(
        "index.html",
        users=users
    )

@app.route("/delete/<int:id>")
def delete(id):

    user = User.query.get(id)

    db.session.delete(user)
    db.session.commit()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
