# # print("Hello World!")

# # name = "meghna "
# # print("The length of string is", len(name))
# # print("the type of num is", type(name))
# # print(name[0:6])

# # upper = name.upper()
# # print(upper)

# # print(name.lower())

# # Title = name.title()
# # print(Title)

# # print(name.capitalize())
# # print(name.casefold())

# # print(name.index("n"))
# # print(name.count("a"))

# # print(name * 5)

# # lastname = "pal"

# # print(name + lastname)

# # #membership operator - in/not in
# # print("m" in name)

# #List
# MyList = ["Apple",  "Banana", "Orange", "Grapes", 1, 2, 45.6, 34.5, True, False]
# print(MyList)

# print(type(MyList))
# print(len(MyList))
# print(MyList[7])

# print(MyList[ :5: -1])

# #Operations

# MyList.append("radhika")
# print(MyList)

# MyList.insert(3, "Pink")

# print(MyList)

# MyList.extend("Blue")

# print(MyList)

# MyList.remove("Banana")
# print(MyList)

# MyList.pop()
# print(MyList)

# nums = [12,65,56.4,45,23,98,33,36.8]

# n = len(nums)
# print(n)
# maximum = max(nums)
# print(maximum)

# minimum = min(nums)
# print(minimum) 

# nums.sort()
# print(nums)

# import statistics as stats

# data = [4, 7, 2, 9, 4, 7, 4]

# # Mean
# mean_val = stats.mean(data)

# # Median
# median_val = stats.median(data)

# # Mode
# mode_val = stats.mode(data)   # may raise StatisticsError if multiple modes

# print("Mean:", mean_val)
# print("Median:", median_val)
# print("Mode:", mode_val)

# MyTuple = (1,34,54,"Green",True)    #TUPLE
# print(MyTuple)
# print(type(MyTuple))
# print(len(MyTuple))
# print(MyTuple[4])

# MyTuple2 = (2,65,87,56)

# print(MyTuple + MyTuple2)

# print(4 in MyTuple)

# a,b,c,d,e = MyTuple
# print(c)

# print(MyTuple.count(54))

# print(MyTuple2.index(56))   

# Dict = {                       ####### Dictionary
#     "name" : "Meghna Pal",
#     "details" : {
#         "roll_no" : 11 ,
#         "city" : "Delhi"
#     }

# }

# print (Dict["name"])

# Dict["age"] = 21

# Dict2 = Dict.copy()
# print(Dict2)

# print(Dict2.items())
# print(Dict2.values())
# print(Dict.keys())

# Dict2.update(["age" : 20])

# print(Dict2)

mySet = {1,6,3,4,"Meg",(76,45,89)}               ###SET
print(mySet)

print(type(mySet))
print(len(mySet))

mySet.pop()
print(mySet)

MyList = ["Apple",  "Banana", "Orange", "Grapes", 1, 2, 45.6, 34.5, True, False]

for i in MyList:
    print(i)

while(i in range(len(MyList))):
    print(MyList[i])
    i = i + 1
