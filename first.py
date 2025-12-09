#file handling->>>> is all about editing , updating,reading and accesing the file 

# ----------------------------------------------------------------------------
# file =open("data.txt","r") # open it in read mode
# content=file.read() # read entire file
# print(content)
# file.close()  # always close the file after opening it 

# read a file line by line-----------------------------------------------------

# file =open("data.txt","r")
# for line in file:
#     print(line)
# file.close()

# writting data to file------------------------------------------------------------

# file=open("data.txt","w")
# file.write("hello this is a new file\ni have some important documents")  # \n ->> move to the next line 
# file.close()

#appending the data------------------------------------------------------------------

# file =open("data.txt","a") # append mode
# file.write("adding more content and previous content will also remain\n ")
# file.close()

#no need to close the file ---------------------------------------------------------

# with open ("data.txt", "r") as file:    #reading
#     print(file.read())

# with open ("data.txt", "w") as file:    #writting
#     file.write("adding the stuff")


#reading method ------------------------------------------------------------

# read -> reads the complete file 
# readline()-> read one line
# readlines()->>. return all list of lines

# with open("data.txt","r") as file:
#     lines=file.readlines()
#     print(lines)