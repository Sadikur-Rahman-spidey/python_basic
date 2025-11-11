print("welcome to calculator")

while True:
    a=int(input("Enter the first number"))
    b=int(input("Enter the second number"))
    c=input("Enter any one operators:-(+,-,*,/,avg(average)):")
    if c=='+':
      print(f"Your ans:-{a+b}")
    elif c=='-':
      print(f"Your ans:-{a-b}")
    elif c=='*':
      print(f"Your ans:-{a*b}")
    elif c=='/':
      print(f"Your ans:-{a/b}")
    elif c=='avg':
      print(f"The average of the number is:- {(a+b)/2}")
    else:
      print("You have entered the wrong operator")

              