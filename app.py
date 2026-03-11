from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "caed081bcebefd0d6a6ff310cc424f52"

@app.route("/", methods=["GET","POST"])
def index():

    weather=None

    if request.method=="POST":
        city=request.form["city"]

        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response=requests.get(url).json()

        weather={
            "city":city,
            "temp":response["main"]["temp"],
            "humidity":response["main"]["humidity"],
            "description":response["weather"][0]["description"]
        }

    return render_template("index.html",weather=weather)

if __name__=="__main__":
    app.run(debug=True)