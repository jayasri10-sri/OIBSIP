print("=====BMI CALCULATOR=====")
try:
    weight=float(input("Enter a Weight(kg):"))
    height=float(input("Enter a Height(m):"))
    if(weight<=0 or height<=0):
        print("Error:Weight and Height must be Positive Value")
    else:
        bmi=weight/(height**2)
        print("\n Your BMI:",round(bmi,2))
    if bmi<18.5:
        category="Under weight"
    elif bmi<25:
        category="Normal"
    elif bmi<30:
        category="Over weight"
    else:
        category="Obese"
    print("Category",category)
except ValueError:
    print("Error:Please enter valid numeric values.") 
