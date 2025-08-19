a=input("Enter text to write to the file: ")
file=open('output.txt','w')
file.write(a+"\n")
print("Data successfully written to output.txt\n")

b=input("Enter additional text to append: ")
file=open('output.txt','a')
file.write(b)
print("Data successfully appended.\n")

file=open('output.txt','r')
file_content=file.read()
print("\nFinal content of output.txt:\n{}".format(file_content))
file.close()


