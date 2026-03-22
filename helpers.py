from flask import render_template, session
import cmath
import math
from numpy import roots
from rounder import round_object


def apology(message, code=400):
    

    def escape(s):
        for old, new in [
            ("-", "--"),
            (" ", "-"),
            ("_", "__"),
            ("?", "~q"),
            ("%", "~p"),
            ("#", "~h"),
            ("/", "~s"),
            ('"', "''"),
        ]:
            s = s.replace(old, new)
        return s

    return render_template("apology.html", top=code, bottom=escape(message)), code


def solve_linear(a,b,choice,dp,special=False):
    answer = round(-b/a,dp)
    steps = []
    if special == True:
        steps.append("since the coefficient for x² for the quadratic equation is zero the equation becomes linear")
    if choice=="yes":
        steps.append("the general solution to a linear equation is x=-b/a")
        steps.append(f"our values are : a = {a} and b = {b}")
        steps.append(f"so {-b}/{a} to {dp} decimal places will equal to {answer}")
    return {"answer":answer , "steps":steps}


def solve_quadratic(a,b,c,choice,dp,special=False):
    steps =[]   
    if special == True:
        steps.append("since the coefficient for x³ the cubic equation is zero the equation becomes quadratic")
    disc = (b**2)-(4*a*c)
    if disc != 0:
        if disc < 0:
            x1 = round_object((-b + cmath.sqrt(disc))/ (2*a),dp)
            x2 = round_object((-b - cmath.sqrt(disc))/ (2*a),dp)
            answer = f"x₁ = {x1} , x₂ = {x2}".replace("j","i")
        else :
            x1 = round((-b + math.sqrt(disc))/ (2*a),dp)
            x2 = round((-b - math.sqrt(disc))/ (2*a),dp)
            answer = f"x₁ = {x1} , x₂ = {x2}"
    else :
        x1 = round(-b/(2*a),dp)
        answer = f"x = {x1}"
    
    if choice=="yes":
        steps.append("the general solution of a quadratic equation is :")
        steps.append(r"\[x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}\]")
        steps.append(f"the values are a = {a}, b = {b} and c = {c}")
        steps.append(r"the first step is solving the disciminant \[b^2 - 4ac \]")
        steps.append(rf"so ({b})²- 4({a})({c}) = {disc}")
        if disc == 0 :
            steps.append(f"since the discriminant is equal 0 the equation will only have one solution rounded to {dp} decimal places")
            den = 2*a
            steps.append(rf"\[ \frac{{{-b}}}{{{den}}} \] ")
        elif disc > 0 :
            steps.append("since the discriminant is greater than zero there are 2 real  solutions :")
            steps.append(rf"\[ x = \frac{{{-b} \pm \sqrt{{{disc}}}}}{{{2*a}}} \]")
        else :
            steps.append("since the discriminant is less than zero there are 2 imaginary solutions")
            steps.append(rf"\[ x = \frac{{{-b} \pm \sqrt{{{disc}}}}}{{{2*a}}} \]")

    return{"answer":answer , "steps":steps}

    
def solve_cubic(a,b,c,d,dp):
    ans =roots([a,b,c,d])
    for i in range(len(ans)):
        ans[i] = round_object(ans[i],dp)

    answers = f"x₁ = {ans[0]} , x₂ = {ans[1]} , x₃ = {ans[2]}".replace("j","i").replace("+0i","").replace("(","").replace(")","")
    return {"answer":answers}


def validator (nums):
    for num in nums:
        try:
            num = int(num)
        except ValueError :
            return None
    return [int(num) for num in nums]

 
def format_linear(nums):
    equ = f""
    if nums[0] != 0 :
        equ += f"{nums[0]}x"
    if nums[1] > 0:
        equ += f"+{nums[1]}"
    elif nums[1] < 0 :
        equ += f"{nums[1]}"
    return equ


def format_quad(nums):
    equ = f""
    if nums[0] != 0 :
        equ += f"{nums[0]}x^2"
    if nums[1] > 0 :
        equ += f"+{nums[1]}x"
    elif nums[1] < 0 :
        equ += f"{nums[1]}x"
    if nums[2] > 0 :
        equ += f"+{nums[2]}"
    elif nums[2] < 0 :
        equ += f"{nums[2]}"
    return equ


def format_cub(nums):
    equ = f""
    if nums[0] != 0 :
        equ += f"{nums[0]}x^3"
    if nums[1] >0:
        equ += f"+{nums[1]}x^2"
    elif nums[1] <0 :
        equ += f"{nums[1]}x^2"
    if nums[2] > 0 :
        equ += f"+{nums[2]}x"
    elif nums[2] < 0 :
        equ += f"{nums[2]}x"
    if nums[3] > 0 :
        equ += f"+{nums[3]}"
    elif nums[3] < 0 :
        equ += f"{nums[3]}"
    return equ


def create_equation(choice , nums , type):
    if choice != "yes" :
        return None
    else :
        match type :
            case "linear":
                return  format_linear(nums)
            case "quadratic" : 
                return format_quad(nums)
            case "cubic":
                return format_cub(nums)
    
     