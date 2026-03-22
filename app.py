from flask import Flask, render_template, request
from helpers import apology ,solve_linear,solve_quadratic,validator,solve_cubic,create_equation
app = Flask(__name__)



@app.route("/")
def index():
   return render_template("index.html")

@app.route("/linear", methods=["GET", "POST"])
def linear():
    if request.method =="GET":
        return render_template("linear.html")
    nums = [request.form.get(x) for x in ["a","b","dp"]]
    nums = validator(nums)
    if nums==None:
        return apology("invalid values")
    a,b,dp = nums
    choice_steps = request.form.get("choice_steps")
    if choice_steps == None :
        choice_steps = "no"
    choice_graph = request.form.get("choice_graph")
    equation = create_equation(choice_graph,nums,"linear")
    if a == 0 :
        return apology("cannot divide by zero")
    answers = solve_linear(a,b,choice_steps,dp)
    return render_template("answer.html",answers = answers, choice_graph =choice_graph, equation = equation)


@app.route("/quadratic",methods=["GET","POST"])
def quadratic():
    if request.method =="GET":
        return render_template("quadratic.html")
    choice_steps = request.form.get("choice_steps")
    if choice_steps == None :
        choice_steps = "no"
    nums = [request.form.get(x) for x in ["a","b","c","dp"]]
    nums = validator(nums)
    if nums==None:
        return apology("invalid values")
    a,b,c,dp = nums  
    if a == 0 :
        answers = solve_linear(b,c,choice_steps,dp,True)
    else:
        answers = solve_quadratic(a,b,c,choice_steps,dp)
    choice_graph = request.form.get("choice_graph")
    equation = create_equation(choice_graph,nums,"quadratic")
    return render_template("answer.html",answers = answers, choice_graph =choice_graph ,equation=equation)
    


@app.route("/cubic",methods=["GET","POST"])
def cubic():
    if request.method =="GET":
        return render_template("cubic.html")
    nums = [request.form.get(x) for x in ["a","b","c","d","dp"]]
    nums = validator(nums)
    if nums==None:
        return apology("invalid values")
    a,b,c,d,dp = nums  
    if a == 0 :
        answers = solve_quadratic(b,c,d,dp,True)
    else :
        answers = solve_cubic(a,b,c,d,dp)
    choice_graph = request.form.get("choice_graph")
    equation = create_equation(choice_graph,nums,"cubic")
    return render_template("answer.html",answers = answers, choice_graph =choice_graph,equation=equation)

if __name__ == "__main__":
    app.run(debug=True) 
    