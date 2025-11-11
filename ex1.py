"""# Écriture dans le fichier
file = open("nombres.txt", "w")
for i in range(1, 11):
    file.write(str(i) + "\n")
file.close()


# Lecture du fichier
file = open("nombres.txt", "r")
print(file.read())
file.close()"""







with open("nombres.txt","w") as file :
    n = 1
    while (n <= 10):
        file.write(f"{n}\n")
        n += 1


with open("nombres.txt","r") as file1 :
    for line in file1:
        print(line)
        print
