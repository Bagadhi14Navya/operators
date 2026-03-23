Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=9
b=6
print(a+b)
15
print(a-b)
3
print(a*b)
54
print(a/b)
1.5
print(a%b)
3
print(a**b)
531441
print(a//b)
1
#assignment
a=4
b=8
a+=b
b
8
a
12
a-=b
a
4
a*-b
-32
a//=b
a
0
a/=b
a
0.0
a**=b
a
0.0
a%=b
a
0.0
a=10
b=15
b+=a
b
25
b-=a
b
15
b*=a
b
150
b/=a
b
15.0
b//=a
b
1.0
b**=a
b
1.0
b%=a
b
1.0
print(b+=a)
SyntaxError: invalid syntax
#comparison
a=2
b=3
a<b
True
a>b
False
a<=b
True
a>=b
False
a==b
False
a!=b
True
#logical
a=6
b=3
a<b and b>a
False
a>b and b<a
True
a<b and b<a
False
a>b and b>a
False
a<=b and b<=a
False
a>=b and b<=a
True
a==b and b==a
False
a!=b and b!=a
True
a<b or b>a
False
#identify
a=5
if type(a) is int:
    print("true")

...     
true
>>> a=3.3
>>> if type(a) is float:
...     print("float")
... 
...     
float
>>> #membership
>>> a=2,3,4,5,6,7
>>> if 2 in a:
...     print(2)
... 
...     
2
>>> if 20 not in a:
...     print(20)
... 
...     
20
>>> #bitwise
>>> a=4
>>> b=3
>>> a&b
0
>>> bin(a)
'0b100'
>>> bin(b)
'0b11'
>>> a=4
>>> b=6
>>> a|b
6
>>> bin(4)
'0b100'
>>> bin(6)
'0b110'
>>> a=5
>>> ~a
-6
>>> a=2
>>> a<<3
16
>>> a=4
>>> a>>5
0
