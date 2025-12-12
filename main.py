def total(bill,tip):
    t=bill+(1+0.01*tip)
    t=round(t,2)
    print("You have to pay",t)
total(150,10)

def cube(n):
    print (n*n*n)
def div(n):
    if n%3==0:
        return cube(n)
    else:
        return False
div(3)
div(4)

def factorial(x):
    '''Factorial of a number'''
    if x==0 or x==1:
        return 1
    else:
        return x*factorial(x-1)
print(factorial.__doc__)
print("factorial of 0:",factorial(0))
print("factorial of 1:",factorial(1))
print("factorial of 2:",factorial(2))
print("factorial of 3:",factorial(3))
print("factorial of 4:",factorial(4))
print("factorial of 5:",factorial(5))

