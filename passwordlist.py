import os
from cryptography.fernet import Fernet
if not os.path.exists("Key"):
    GeneratedKey = Fernet.generate_key()
    KeyFile  = open("Key", "wb")
    KeyFile.write(GeneratedKey)
    KeyFile.close()
KeyFile = open("Key", "rb")
VariableKey = KeyFile.read()
KeyFile.close()
Cipher = Fernet(VariableKey)
WhileCheck = True
Code = None
NewPassword = None
PasswordList = []
if os.path.exists("Password.txt"):
    ReadFile = open("Password.txt", "r")
    for line in ReadFile:    
        encrypted_line = line.strip()      
        decrypted_password = Cipher.decrypt(encrypted_line.encode()).decode()
        PasswordList.append(decrypted_password)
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
        for password in PasswordList:
            EncryptedPassword = Cipher.encrypt(password.encode()).decode()
            PasswordFile.write(EncryptedPassword + "\n")
        PasswordFile.close()
        WhileCheck = False



    