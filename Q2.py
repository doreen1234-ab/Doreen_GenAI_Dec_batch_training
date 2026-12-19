list_marks=[78, 35, 92, 40, 61]
tup_marks=(78, 35, 92, 40, 61)
print(list_marks)
print(type(list_marks))

print(tup_marks)
print(type(tup_marks))

#--For the list
print("The highest mark is " ,max(list_marks))
print("The lowest mark is " ,min(list_marks))

#--For the tuple
print("The highest mark is " ,max(tup_marks))
print("The lowest mark is " ,min(tup_marks))

#--For the list
passed=[x for x in list_marks if x>=40]
print("Number of students who scored at least 40 marks is " ,len(passed))

#--For the tuple
passed=[x for x in tup_marks if x>=40]
print("Number of students who scored at least 40 marks is " ,len(passed))

#--For the list
result = min(list_marks) >= 0 and max(list_marks) <= 100
print(result)

#--For the tuple
result = min(tup_marks) >= 0 and max(tup_marks) <= 100
print(result)


#Modified list and tuple vales
list_marks=[78, 35, 92, 40, 101]
tup_marks=(-8, 35, 92, 40, 61)
#--For the list
result = min(list_marks) >= 0 and max(list_marks) <= 100
print(result)

#--For the tuple
result = min(tup_marks) >= 0 and max(tup_marks) <= 100
print(result)

#The results became false 
#max(list_marks)<=100 became false. Even though min(...) was true, the 'and' statement can only be true if both values are true. Same reasoning applies to the tuple.

    

