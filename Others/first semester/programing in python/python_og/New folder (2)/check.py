# removing decimal part on any number
def function1(v):
    integer_part = int(v)
    decimal_part = int(round((v - integer_part) * 100))
    print(decimal_part)
x=function1(1275.49)  


