from flask import Flask, render_template, request, redirect, url_for, session
import random

#setup flask application
app = Flask(__name__)

#for securing the user's session 
app.secret_key = "key123"

#redirecting to home page
@app.route("/")
def homepage():
    return render_template("homepage.html")

#page for displaying info about website
@app.route("/about")
def about():
    return render_template("about.html")

#page for displaying flashcards
@app.route("/flashcards")
def flashcards():
    return render_template("flashcards.html")

@app.errorhandler(404)
def not_found(error):
    return "Page not found", 404



