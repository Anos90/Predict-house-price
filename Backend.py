from flask import Flask
from flask import render_template
from flask import request
import pickle as pkl

app= Flask(__name__)

@app.route("/",methods=["GET","POST"])
def home():
    if request.method == "POST":
            lat = request.form.get("lat")
            lon = request.form.get("lon")
            age = request.form.get("age")
            rooms = request.form.get("rooms")
            beds = request.form.get("beds")
            pop = request.form.get("pop")
            house = request.form.get("house")
            inc = request.form.get("inc")
            loc = request.form.get("loc")
            data = [lat,lon,age,rooms,beds,pop,house,inc,loc]
            with open("forest.pkl","rb") as f:
                forest = pkl.load(f) 
            dic =  {'1H Ocean': 0, 'Inland': 1, 'Island': 2, 'Near Bay': 3, 'Near Ocean': 4}
            data[-1] = dic[loc]
            return render_template("result.html",resu = forest.predict([data])[0])
    return render_template("index.html")

@app.route("/res",methods=["GET","POST"])
def resul():
    return render_template("result.html",resu = None)

app.run(host = "localhost", debug = True, port = 5001)