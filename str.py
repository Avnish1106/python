#start index:
#forward direction
name="rajeshkumar"
print(name[2:-5:1])
print(name[:-5:1])
#reverse direction
print(name[-3:-7:-1])
print(name[:-7:-1])
#end index:
#forward direction
print(name[6:-2:1])
print(name[6::1])
#reverse direction
print(name[-3:-7:-1])
print(name[-3::-1])     
#step value 1
name="rajeshkumar"
print(name[1:-3:2])
print(name[1:-3:])
#task  tuesday
lang="python programming language"
print(lang[:6:])
print(lang[-8::])
print(lang[7:18:])
print(lang[:-9:-1])
print(lang[5::-1])
print(lang[::-1])

#String Methods
#Resuable Block of code
#perform operations on string
name="AvnishDeshpande1234"
print(name.upper())
print(name.lower())
institute="Thekiranacademy"
print(institute.title())
print(institute.capitalize())

print(institute.isalpha())
print(name.isnumeric())
print(name.isalnum())
print(name.replace("v","n"))
name="vaibhav"
print(name.index("i"))
print(name.index("a"))
print(name.index("a",3))

#split method
name="vijay"
print(name.split())
print(name.split("a"))
institute1="the kiran academy"
print(institute1.startswith("t"))
print(institute1.startswith("k",4))
#ends with
print(institute1.endswith("y"))
print(institute1.endswith("e",2))
#count
print(institute1.count("a"))
print(institute1.count("a",4,9))
print(institute1.count("a",9))
name1=['java','by','kiran']
ins=" ".join(name1)
print(ins)
print(name.center(15," "))
name2="vijay varun verma"
print(name2.strip("v"))
print(name2.rstrip())
print(name2.lstrip())


'''
for var in iterable:
    //block of code
'''
# name3="rajesh"

# for char in name3:
#     print(char) 

print("start")
name="ram"
for char in name:
    print(char)
print("stop")
number="123456"
for sum in number:
    sum=int(sum)
    sq=sum**2
    print(f"Square of {sum} is {sq}")
for num in number:
    num=int(num)
    cube=num**3
    print(f"cube of {num} is {cube}")

name5="avnish"
for nm in name5:
    print(nm.upper())
   