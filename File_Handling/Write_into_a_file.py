# file = open("dummywrite.txt","w") # if file does not exists, it creates a new file in the same directory where the file exist
# file.write("Hello World")# writes only a single line at a time
# file.writelines(["line number 1 \n","line number 2 \n","line number 3 \n","line number 4 \n",]) # we are adding lines ny using writelines([list]) function which takes a list as a input
# file.close()
#
# ##====================working with with ==================================================================
# with open("dummywrite.txt","a") as file:## if I use "w" then if i run the entire file as a whole, the first 1-4 line data is deleted so I use "a" meaning append
#     file.writelines(["line number 5 \n","line number 6 \n","line number 7 \n","line number 8 \n",]) # we are adding lines ny using writelines([list]) function which takes a list as a input

## w	Write / overwrite	Creating output files
## a	Append data	Adding logs or records
## x	Create new file	Avoiding accidental overwrites
## r+	Read and write	Modifying existing file
## rb	Read binary	Reading images, PDFs
## wb	Write binary	Saving binary files

##===============================================================================================================
##to create a file at a particular location\
# with open(r"D:\PythonHelloWorld\toCreateAtANewLocation.txt","w") as file:
#     file.write("TO CREATE A FILE AT A PARTICULAR LOCATION")