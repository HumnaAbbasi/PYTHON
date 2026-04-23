# add numbers
def add(a,b):
    print(a+b)
add(4,5)

# squaring and return 
def square (x):
    return (x * x)
result = square (4)
print (result)

#check even or odd 
def check (n):
    if n % 2 == 0:
     return "even "
    else:
     return "odd"
result = check(2)
print(result)

#greater 
def greater (a,b):
   if a>b:
      return a 
   else:
      return b 
result=greater(12,22)
print(result)
