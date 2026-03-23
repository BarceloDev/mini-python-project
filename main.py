import os
import shutil

#Criar um diretório

folderName = str(input("Enter the folder name: "))

def create_folder(folderName):
    os.makedirs(folderName, exist_ok=True)

create_folder(folderName)

#Criar um arquivo

fileName = str(input("Enter your file name: "))
fileContent = str(input("Enter the file content: "))

def create_file(folderName, fileName, fileContent):
    with open(f"{folderName}/{fileName}", "w") as file:
        file.write(fileContent)

create_file(folderName, fileName, fileContent)

#Copiar diretório

shutil.copy(f"{folderName}/{fileName}", "./")
print(fileContent)