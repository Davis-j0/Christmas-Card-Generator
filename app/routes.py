from flask import Blueprint
from flask import render_template

main = Blueprint('main',__name__)
welcome_message= "Welcome to Christmas Card Studio!"


@main.route("/create")
def card_create():
    return render_template('create.html',name = "Welcome to the Card Creator!")
@main.route("/")
def home():
    return render_template('index.html', name=welcome_message)