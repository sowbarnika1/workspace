import os

if os.path.exists("rag.txt"):
    with open("rag.txt", "a") as f:
        f.write("Savings account minimum balance is 5000.\n")
else:
    with open("rag.txt", "x") as f:
        f.write("this is my first file handling program\n")

with open("rag.txt", "r") as f:
    print(f.read())
