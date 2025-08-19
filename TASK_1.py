
try:
    file=open('sample.txt','r')
    file_read=file.readlines()
    z=1
    for i in file_read:
        k=i.replace('\n','')
        print('Line{}: {}'.format(z,k))
        z=z+1
    file.close()

except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found")