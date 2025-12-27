from flask import Flask, render_template,redirect,request
from oper import *

app=Flask(__name__)

# @app.route("/deleted/<status>")
@app.route("/",methods=["GET","POST"])
def homepage(status=""):
    if request.method=="POST":
       status = register_student(request.form["sname"],request.form["sage"],request.form["scourse"],request.form["sfees"],request.form["sadd"])
    data= read_json()
    return render_template("index.html",data=data,status=status)


@app.route("/delete/<id>")
def delete_rec(id):
    result=delete_student(id)
    return redirect("/")

@app.route("/update/<id>",methods=["GET","POST"])
def update_rec(id):
    result=update_student(id,request.form["sname"],request.form["sage"],request.form["scourse"],request.form["sfees"],request.form["sadd"])
    return render_template("update.html")

if __name__=="__main__":
    app.run(debug=True,host="0.0.0.0")