## Dictionary uses{} it is like HashMap in java
##      key    value
users={"name":"rajja","id":"1000","salary":"100000"}

# users.clear() # deletes all elements inside of dictionary
# print(users)

# back_up=users.copy()# creates a copy of dictionary
#print(back_up)

# print(users.keys()) ## access keys
# print(users.values())## access values

#print(users.items()) # access key-value pairs

# users.update({"Addresss":"street No 7","post":"SD"}) # add pairs at the end of the dictionalry
# print(users)

##========================MERGE 2 DICTIONARIES=========================
users2={"Phone":"123456","email":"abc@gmail.com"}
#users.update(users2) ## merges 2 dictionaries in the first one
# print(users)

#print(len(users))  #gives no of key:value pairs in the dictionary

# users.popitem() # removes the last pair
# print(users)

# users.pop("name")# use to remove element using key
# print(users)
##  TRAVERSE THROUGH KEYS
# for i in users.keys():
#     print(i)
##  TRAVERSE THROUGH VALUES
# for i in users.values():
#     print(i)

#### TRAVERSE THROUGH KEY AND VALUES
# for key,value in users.items():
#     print(key,":",value)




