try:
    num=10/0
    print(num)

except ZeroDivisionError:
    print("division by zero is not possible")
finally:
    print("this is finally block")