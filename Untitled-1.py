import operator


a = int(input("введите первое число"))
operator = input("введите операцию(+,-,*,/,//,%,**,==,!=,>,<,>=,<=,&,|,^,~,<<,>>,and,or,not,in,not in,is,is not): ")
b = int(input("введите второе число"))

if operator == "+":
    print(a+b)
elif operator == "-":
    print(a-b)
elif operator == "*":
    print(a*b)
elif operator == "/":
    if b !=0:
       print(a/b)
    else:
        print("делить на 0 нельзя")
elif operator == "//":
    if b !=0:
       print(a//b)
    else:
        print("делить на 0 нельзя")
elif operator == "%":
    if b !=0:
       print(a%b)
    else:
        print("делить на 0 нельзя")
elif operator == "**":
    print(a**b)
elif operator == "==":
    print(a==b)
elif operator == "!=":
    print(a!=b)
elif operator == ">":
    print(a>b)
elif operator == "<":
    print(a<b)
elif operator == ">=":
    print(a>=b)
elif operator == "<=":
    print(a<=b)
elif operator == "and":
    x=int(input("введите число для сравнения"))
    print(a>x and b>x)
elif operator == "or":
    x=int(input("введите число сравнения"))
    print(a>x or b>x)
elif operator == "not":
    x=int(input("введите число для сравнения"))
    print(not(a>x and b>x))
elif operator == "&":
    print(a&b)
elif operator == "|":
    print(a|b)
elif operator == "^":
    print(a^b)
elif operator == "~":
    print(~a)
    print(~b)
elif operator == "<<":
    print(a<<b)
elif operator == ">>":
    print(a>>b)
elif operator == "in":
    c=int(input("введите число для списка"))
    d=int(input("введите число для списка"))
    v=int(input("введите число для проверки есть ли в списке"))
    list=[a,b,c,d]
    if v in list:
        print("true")
    else:
        print("false")
elif operator == "not in":
    c=int(input("введите число для списка"))
    d=int(input("введите число для списка"))
    v=int(input("введите число для проверки есть ли в списке"))
    list=[a,b,c,d]
    if v not in list:
        print("true")
    else:
        print("false")
elif operator == "is":
    if a is b:
        print("true")
    else:
        print("false")
elif operator == "is not":
    if a is not b:
        print("true")
    else:
        print("false")