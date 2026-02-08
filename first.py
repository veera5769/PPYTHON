with open("D:\PPYTHON\small.csv","w") as file:
    file.write("name,sub,marks,grade\nsai,maths,78,o\nveera,telugu,99,o")



import csv
with open("D:\PPYTHON\small.csv","r")as f:
    reader=csv.reader(f)
    for i in reader:
        print(i)

