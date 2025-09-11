from flask import Flask, render_template, request
import random as r

app = Flask(__name__)

@app.route("/", methods =["GET","POST"])
def bazinga():
    if request.method == "POST":
        ime1 = request.form.get("ime1")
        ime2 = request.form.get("ime2")
        if ime1=="Matic" or ime2 =="Matic":
            return render_template("app.html", rezultat=f"{ime1} ❤ {ime2} = {r.randint(90,100)}%")
        elif ime1=="Gašper" or ime2 =="Gašper":
            return render_template("app.html", rezultat=f"{ime1} ❤ {ime2} = {r.randint(0,5)}%")
        elif ime1=="" or ime2=="":
            return render_template("app.html", rezultat=f"{ime1} ❤ {ime2}=0%")
        return render_template("app.html", rezultat=f"{ime1} ❤ {ime2} = {r.randint(0,100)}%")
    return render_template("app.html")



app.run(debug=True)