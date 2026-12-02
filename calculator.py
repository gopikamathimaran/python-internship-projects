conversion_factors={
    "km_to_miles":0.621371,
    "kg_to_pounds":2.20462,
    "celsius_to_fahrenheit":1.8
}
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("invalid input!please enter a number.") 
def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return"cannot divide by zero!"
        return a/b
def km_to_miles(km):
    return km * conversion_factors["km_to_miles"]
def celsius_to_fahrenheit(celsius):
    return(celsius*conversion_factors["celsius_to_fahrenheit"])+32
def kg_to_pounds(kg):
    return kg * conversion_factors["kg_to_pounds"]
def unit_conversion():
    while True:
        print("\nunit conversion")
        print("1.kilometres to miles")
        print("2.celsius to fahrenheit")
        print("3.kilograms to pounds")
        print("4.back to main menu")
        choice = input("enter your choice(1-4):")
        if choice=="1":
            km =read_number("enter kilometres:")
            result =km_to_miles(km)
            print("miles:",result)
        elif choice == "2":
              celsius =read_number("enter temperature in celsius:")
              result =celsius_to_fahrenheit(celsius)
              print("fahrenheit:",result)
        elif choice == "3":
              kg = read_number("enter weight in kilograms:")
              result = kg_to_pounds(kg)
              print("pounds:",result)
        elif choice=="4":
              print("Returning to main menu...")
              break
        else:
           print("invalid choice! please select 1 to 4.")
def main():
    while True:
        print("welcome to my calculator!")
        print("1.addition")
        print("2.subtraction")
        print("3.multiplication")
        print("4.division")
        print("5.unit conversion")
        print("6.quit")
        choice=input("enter your choice(1-6):")
        if choice =="1":
            num1 = read_number("enter first number:")
            num2 = read_number("enter second number:")
            result =add(num1,num2)
            print("result:",result)
            print("you selected addition")
        elif choice =="2":
            num1 =read_number("enter first number:")
            num2 =read_number("enter second number:")
            result=subtract(num1,num2)
            print("result:",result)
            print("you selected subtraction")
        elif choice =="3":
            num1 =read_number("enter first number:")
            num2 =read_number("enter second number:")
            result=multiply(num1,num2)
            print("result:",result)
            print("you selected multiplication")
        elif choice =="4":
            num1 =read_number("enter first number:")
            num2 =read_number("enter second number:")
            result=divide(num1,num2)
            print("result:",result)
            print("you selected divison")
        elif choice =="5":
            unit_conversion()
        elif choice =="6":
             print("thank you for using calculator!")
             break
        else:
            print("invalid choice! please select 1 to 6.")
if __name__=="__main__":
    main()