from flask import Flask, render_template , url_for , request

app=Flask(__name__)

@app.route("/")
def main():
    return render_template("index.html")

@app.route("/simple")
def simple():
    return render_template("simple.html")


@app.route("/calculate" , methods=["post"])
def calculate():
    firstnumber=int(request.form["firstnumber"])
    secondnumber=int(request.form["secondnumber"])
    operation=request.form["operation"]
    note=""
    if operation=="plus" :
        note="addition was performed successfully"
        result= firstnumber + secondnumber
    elif operation=="minus":
        note="subraction was performed successfully"
        result= firstnumber - secondnumber
    elif operation=="multiply":
        note="multiplication was performed successfully"
        result= firstnumber * secondnumber
    elif operation=="divide":
        note="division was performed successfully"
        result= firstnumber / secondnumber
    else:
        note="there is an error ! try something else "
        return render_template("simple.html" , note=note)
    return render_template("simple.html" , result=result , note=note)
      
    





if __name__=="__main__" :
    app.run(debug=True)