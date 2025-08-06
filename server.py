from datetime import datetime
import requests
from flask import Flask, render_template
import random


app = Flask(__name__)

@app.route("/")
def home():
    MY_NAME = "Cagninas Sr"
    CURRENT_DATE = datetime.today().year
    random_number = random.randint(1, 100)
    return render_template('index.html', num=random_number, my_name=MY_NAME, year=CURRENT_DATE)

@app.route("/guess/<name>")
def guess(name):

    params = {
        "name": name,
    }

    response_gender = requests.get('https://api.genderize.io', params=params)
    data_gender = response_gender.json()
    gender= data_gender['gender']


    response_age = requests.get('https://api.agify.io', params=params)
    data_age = response_age.json()
    age = data_age['age']


    return render_template('guess.html', name=name.capitalize(), gender=gender, age=age)

@app.route("/blog")
def blog():
    response_blog = requests.get('https://api.npoint.io/c790b4d5cab58020d391')
    data_blog = response_blog.json()

    return render_template('blog.html', posts=data_blog)
if __name__ == "__main__":
    app.run(debug=True)