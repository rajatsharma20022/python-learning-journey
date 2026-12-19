## a tuple is similar to a list, but you cannot modify its elements after creating it.
## it used () vs list []
## 0  1  2  3  4
a=(12,13,14,15,23)

## len() => to find the length of tuple
#print(len(a))

# b=3 # it is a int data type
# c=(1,) # it is a tuple
# print(a)
# print(type(a))
# print(a[2]) # accessing values using index
# print(type(b),type(c))

##===========loop through the tuple===============
# for value in a:
#     print(value)

##=====using for loop=========

# for i in range(0,5):
#     print(a[i])
##----------------------------------------------------------------------------------------------
## since tuple is inmutable, we have to first convert in into list first in order to modify it
# a=list(a)  #THIS METHOD CONVERTS TUPLE INTO THE LIST AND STORE IT AT THE SAME  VARIABLE NAME
# print(type(a)) # now it is a list data type
# a.insert(3,5555)
# print(a)
# a=tuple(a) # back to tuple
# print(type(a))