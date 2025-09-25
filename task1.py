try:
    file=open ("sample.txt","r")
    r=file.readline()
    c=file.readline()
    file.close()
    print("Reading file content")
    print("Line 1: ",r)
    print("Line 2: ",c)
except FileNotFoundError:
    print("Error: The file 'sample.txt' was not found")
