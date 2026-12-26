## python \ interpreted \ as escape sequence so we write r means treate it as row text
#file = open(r"/File_Handling/Demo.txt", "r")
#context = file.read()## to read full file context
# context = file.readline() ## read a line if run again It will read next Line.
# print(context)
# file.close()


##=============================================================================
## WHEN WE USE WITH, WE DO NOT NEED TO CLOSE THE FILE
# with open(r"D:\PythonHelloWorld\Demo.txt","r") as file:
#     #print(file.read())
#      for i in range(0,21):
#          print(file.readline())