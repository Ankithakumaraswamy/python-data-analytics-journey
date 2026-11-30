try:
    a = int(input("enter number "))
    b = int(input("enter number "))
    result = a / b
except ZeroDivisionError:
    print("zero cannot be divided")
except ValueError:
    print("enter valid number")
else:
    print(result) # runs ONLY if no error
finally:
    print("done")