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
MasterKeyVariable = True
WhileCheck = True
Code = None
NewPassword = None
CorrectMasterKey = None
TestMasterKey = None
PasswordList = []
if os.path.exists("Password.txt"):
    ReadFile = open("Password.txt", "r")
    for line in ReadFile:    
        encrypted_line = line.strip()      
        decrypted_password = Cipher.decrypt(encrypted_line.encode()).decode()
        PasswordList.append(decrypted_password)
    ReadFile.close()
while MasterKeyVariable:
    os.system('cls')
    if not os.path.exists("MasterKey"):

        if os.path.exists("Password.txt"):
            print("ОБНАРУЖЕНА ПОПЫТКА ВЗЛОМА! Файл MasterKey был удален.")
            print("Доступ к существующей базе паролей заблокирован.")
            input('Нажмите Enter, чтобы продолжить...')
            exit()

        print("Введите новый мастер-ключ")
        masterkey = input('Ввод:')
        EncryptedMaster = Cipher.encrypt(masterkey.encode()).decode()
        MasterFile = open("MasterKey", "w")
        MasterFile.write(EncryptedMaster)
        MasterFile.close()
        print("Мастер ключ был добавлен!")
        input('Нажмите Enter, чтобы продолжить работу программы')
    elif  os.path.exists("MasterKey"):
        print("Введите мастер-ключ, чтобы продолжить")
        TestMasterKey = input('Ввод:')
        MasterFile = open("MasterKey", "r")
        SavedMasterEncrypted = MasterFile.read().strip()
        MasterFile.close()
        CorrectMasterKey = Cipher.decrypt(SavedMasterEncrypted.encode()).decode()
    if TestMasterKey == CorrectMasterKey:
            MasterKeyVariable = False  
    else:
            print("Мастер-ключ введён неверно!")
            input('Нажмите Enter, чтобы попробовать снова...')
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



    