Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#upper
a="amrutha"
a.upper()
'AMRUTHA'
a="VIJAYAWADA"
a.lower()
'vijayawada'
#capitalize()
#title()
a="amrutha"
a.capitalize
<built-in method capitalize of str object at 0x000001D095A35C50>
9
a.capitalize()
'Amrutha'
a="i am from vijayawada"
a.title()
'I Am From Vijayawada'
a.capitalize()
'I am from vijayawada'
#to check true or false
a="amrutha"
a.isupper()
False
a.islower()
True
b="vijaya wada"
b.isalpha()
False
b="vijayawada"
b.isalpha()
True
a.startswith("v")
False
b.startswith("V")
False
b.startswith("v")
True
b.endswith("a")
True
c="12345"
c.isnum()
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    c.isnum()
AttributeError: 'str' object has no attribute 'isnum'. Did you mean: 'isalnum'?
c.isdigit()
True
a="amrutha@123"
a.isalnum()
False
a="amrutha123"
a.isalnum()
True
#split()
a="a b c d e"
a.split()
['a', 'b', 'c', 'd', 'e']
#join()
a="a","b","c","d"
"".join(a)
'abcd'
#if you want spaces give space b/w quotes
" ".join(a)
'a b c d'
#concatenation
a="amrutha"
b="varshini"
print(a+b)
amruthavarshini
print(a+" "+b)
amrutha varshini
fname="amrutha"
lname="varshini"
print(fname+lname)
amruthavarshini
print(fname+" "+lname)
amrutha varshini
#to get first letters capital use the method title()
print(fname.title()+" "+lname.title())
Amrutha Varshini
#we can simplify by using one time
print(fname+" "+lname).title()
amrutha varshini
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    print(fname+" "+lname).title()
AttributeError: 'NoneType' object has no attribute 'title'
print((fname+" "+lname).title())
Amrutha Varshini
fname="amrutha"
print((fname).captalize())
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    print((fname).captalize())
AttributeError: 'str' object has no attribute 'captalize'. Did you mean: 'capitalize'?
print((fname).capitalize())
Amrutha
#for single name we can give capitalize
#formatting-use to add additional string
a=12
b=8
print(a+b)
20
print("the sum is",a+b)
the sum is 20
#we should (,) here otherwise it takes a+b also
>>> b="vijayawada"
>>> print("the city is",b)
the city is vijayawada
>>> #.format-will use {}
>>> a="amrutha"
>>> b="varshini"
>>> print("hello{}{}".format(a,b))
helloamruthavarshini
>>> #to get spaces
>>> print("hello {} {}".format(a,b))
hello amrutha varshini
>>> #to add additional info
>>> print("hello {} hi {}".format(a,b))
hello amrutha hi varshini
>>> #to print in next line
>>> print("hello {}\nhi {}".format(a,b))
hello amrutha
hi varshini
>>> #fstring
>>> #we should keep f before quotes only
>>> a="amrutha"
>>> b="varshini"
>>> print(f"hello {a}{b}")
hello amruthavarshini
>>> #if u required space
>>> print(f"hello {a} hi {b}")
hello amrutha hi varshini
>>> a=2
>>> b=3
>>> print(a*b)
6
>>> print("the product is {}".capitalize(a*b))
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    print("the product is {}".capitalize(a*b))
TypeError: str.capitalize() takes no arguments (1 given)
>>> print("the product is {}".format(a*b))
the product is 6
>>> print(f"the product is {a*b}")
the product is 6
>>> c=a*b
>>> print("the product is {}".format(c))
the product is 6
>>> print(f"the product is {c}")
the product is 6
