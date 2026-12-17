# num=100
# print(type(num))
# print(num)
# num1=31.5
# print(type(num1))
# print(num1)
# num2=3+10j
# print(type(num2))
# print(num2)
# name="Avnish Deshpande"
# print(type(name))
# print(name)
# print(name[1])
# print(name[-1])
# print(name[:6:1])
# print(name[7::])
# print(name[:-10:-1])
# print(name[-10::-1])
# print(name[0::])
# print(name[::-2])
# print(name[:9:2])


# String Methods
mad="this is python programming"
print(mad.upper())
print(mad.lower())
print(mad.title())
print(mad.capitalize())
print(mad.replace("s","m"))
print(mad.isalnum())
print(mad.isalpha())
print(mad.isnumeric())
print(mad.startswith("a"))
print(mad.endswith("g"))
print(mad.split("p"))
aa=['iam','python','programmer']
ins=" ".join(aa)
print(ins)
print(mad.count("p"))
print(mad.center(110," "))
print(mad.strip("g"))
print(mad.lstrip("t"))
print(mad.rstrip("g"))

#for loop
numb=[10,20,30,40,50]
for num in numb:
    num=int(num)
    num=num//2
    print(f"Division of {numb} is {num}")

    course="python"
    reverse=" "
    for c in course:
        reverse=c+reverse
    print(reverse)
        