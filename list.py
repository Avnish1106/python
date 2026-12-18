# #collective datatypes
# #lists
# '''
# list are the comma seprated values within[]
# syntax:
#     var=[v1,v2,v3,vn]
# '''
# numbers=[10,20,30,40,50]
# students=["swapnil","omkar","Avnish"]
# print(type(numbers))
# print(type(students))
# course=["java","python","data science","web development"]
# print(type(course))

# #ordered
# numbers=[10,20,30,40,50,60]
# print(numbers)
# numbers1={10,20,30,40,50,60}
# print(numbers1)

# #mutable
# numbers2=[10,20,3000,40,50]
# numbers2[2]=30
# print(numbers2)

# numbers3={10,20,3000,40,50}
# # numbers3[2]=30
# print(numbers3)

# #hetrogeneous collection of elements
# numbe=[10,5.5,True,"Avnish",[1,2,3,4],(1,2,3,4),{5,6,7}]
# print(numbe)

# #duplicates
# students=["swapnil","Avnish","omkar","Swapnil"]
# print(students)
# studentss={"swapnil","Avnish","omkar","Swapnil"}
# print(studentss)

# number5=[10,20,30,40,50]
# num=number5[4]
# print(num)

# print(number5[2:4:1])
# print(number5[-2:-5:-1])
# salaries =[10000,20000,30000,40000,50000,60000]
# print(salaries[-2])
# print(salaries[-1])
# salary=salaries[-1]*5/100
# print(salary)
# salari=salaries[1::1]
# print(salari)
# salar=salaries[-1::-2]
# print(salar)
numbers=[10,20,[11,22,33,44,[1,2,3,4],55,66],30,40,50,60,70]
print(numbers[1])
print(numbers[-5])
print(numbers[2][4][2])
print(numbers[3:6:1])
print(numbers[2][4][1::1])
a=10
b=20
print(a+b)
print(a-b)
print(a*b)