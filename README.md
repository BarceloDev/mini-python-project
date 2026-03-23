# 📁 File & Folder Automation Script (Python)

## 📌 Descrição
Este projeto é um script simples em Python que automatiza operações básicas de manipulação de arquivos e diretórios. Ele permite:

- Criar uma pasta
- Criar um arquivo dentro dessa pasta
- Escrever conteúdo no arquivo
- Copiar o arquivo para o diretório atual
- Exibir o conteúdo criado

É um projeto introdutório útil para praticar manipulação de sistema de arquivos com Python.

---

## ⚙️ Funcionalidades

### 1. Criar diretório
O usuário informa o nome da pasta, e o script cria automaticamente (caso não exista).

### 2. Criar arquivo
O usuário define:
- Nome do arquivo
- Conteúdo do arquivo

O script cria o arquivo dentro da pasta e escreve o conteúdo fornecido.

### 3. Copiar arquivo
O arquivo criado é copiado para o diretório raiz do projeto.

### 4. Exibir conteúdo
O conteúdo do arquivo é exibido no terminal.

---

## 🧠 Conceitos utilizados

- Manipulação de arquivos (`open`, `write`)
- Manipulação de diretórios (`os.makedirs`)
- Cópia de arquivos (`shutil.copy`)
- Entrada de dados via terminal (`input`)
- Uso de funções em Python

---

## 🚀 Como executar

### Pré-requisitos
- Python 3 instalado

### Passos

1. Clone o repositório ou copie o script:
```bash
git clone https://github.com/BarceloDev/mini-python-project