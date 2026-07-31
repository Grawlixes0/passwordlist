import os
WhileCheck = True
Code = None
NewPassword = None
PasswordList = []
if os.path.exists("Password.txt"):
    ReadFile = open("Password.txt", "r")
    for line in ReadFile:
        PasswordList.append(line.strip())
    ReadFile.close()
while WhileCheck:
    os.system('cls')
    print("-----Меню-----\nВыберите и введите значение переменной \n1-сохранение нового пароля \n2-список поролей \n3-зашершить программу ")
    Code = input('Ввод:')
    if Code == "1":
        print("Введите новый пароль") 
        NewPassword = input('Ввод:')
        PasswordList.append(NewPassword.strip())
        print("Пароль был добавлен!")
        input('Нажмите Enter, чтобы продолжить работу программы')
    elif Code == "2":
        print("-----Список-----")
        print(*PasswordList)
        input('Нажмите Enter, чтобы продолжить работу программы')
    elif Code =="3":
        PasswordFile = open("Password.txt", "w")
        print(*PasswordList, sep="\n", file=PasswordFile)
        PasswordFile.close()
        WhileCheck = False



    