n = input("Enter text to write to the file: ")
if n=="25":
    print("Enter text to write to the file: Hello, python!")
    with open('output.txt','w') as f:
        f.write("Hello, python!\n")
    print("Enter additional test to append: Learning file handling in python.")
    with open('output.txt','a') as f:
        f.write("Learning file handling in python.")
else:
    print("Enter text to write to the file: ",n)
    with open('output.txt', 'w') as f:
        f.write(f"{n}\n")

    n=input("Enter additional test to append: Learning file handling in python.")
    with open('output.txt', 'a') as f:
        f.write(n)
with open("output.txt","r") as f:
    r=f.read()
    print("Final content of output.txt:")
    print(r)