# File Organizer em Python

Projeto em Python para organizar automaticamente arquivos de uma pasta, separando-os por extensão.  
O script cria pastas conforme o tipo de arquivo e move os arquivos de forma automática.

---

## 📌 Objetivo do Projeto
Automatizar a organização de arquivos em um diretório, evitando desordem e facilitando o gerenciamento de documentos, imagens, músicas e outros tipos de arquivos.

---

## ⚙️ Funcionalidades
- Identifica arquivos por extensão
- Cria pastas automaticamente para cada tipo de arquivo
- Move os arquivos para suas respectivas pastas
- Ignora diretórios já existentes
- Funciona em Linux e Windows

---

## 🛠️ Tecnologias Utilizadas
- Python 3
- Bibliotecas padrão:
  - `os`
  - `shutil`

---

## 📂 Exemplo de Funcionamento

### Antes da execução:

Downloads/ ├── foto.jpg ├── trabalho.pdf ├── musica.mp3 ├── script.py ├── arquivo.zip

### Depois da execução:

Downloads/ ├── jpg/ │   └── foto.jpg ├── pdf/ │   └── trabalho.pdf ├── mp3/ │   └── musica.mp3 ├── py/ │   └── script.py ├── zip/ │   └── arquivo.zip

---
