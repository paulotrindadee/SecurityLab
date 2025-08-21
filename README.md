
# 🔐 SecurityLab – Laboratório de Segurança Básico

Bem-vindo ao **SecurityLab**, um projeto prático e didático para iniciantes em **Segurança da Informação e Redes**.  
Aqui você vai encontrar scripts, guias e exemplos de como aplicar conceitos básicos de segurança digital.

---

## 📌 Objetivo do Projeto
O objetivo é mostrar de forma simples como funcionam alguns conceitos de segurança, como:
- Segurança de senhas
- Scanner de rede básico
- Regras de firewall
- Checklist de boas práticas

Esse projeto pode ser usado como **portfólio** para mostrar seus conhecimentos em segurança.

---

## ⚙️ Pré-requisitos

Antes de rodar o projeto, você precisa instalar algumas ferramentas:

### 1. Instalar o Python
Baixe o Python no site oficial:  
👉 [Download Python](https://www.python.org/downloads/)

Durante a instalação, **marque a opção "Add Python to PATH"**.

### 2. Instalar o VS Code
Baixe o Visual Studio Code:  
👉 [Download VS Code](https://code.visualstudio.com/)

### 3. Extensões recomendadas para o VS Code
- Python (by Microsoft)
- Code Runner (para rodar scripts com 1 clique)
- Markdown All in One (para visualizar arquivos `.md`)

### 4. Clonar ou baixar este projeto
Se você tiver **Git** instalado, rode no terminal:
```bash
git clone https://github.com/seu-usuario/SecurityLab.git
```

Se não tiver Git, apenas **baixe o ZIP** e extraia.

---

## 🚀 Como rodar os scripts

### 1. Verificador de Senhas
Navegue até a pasta e rode:
```bash
python password_checker/password_checker.py
```
Ele vai pedir para você digitar uma senha e avaliar se ela é forte ou fraca.

📘 **O que esse script faz?**
- Verifica se a senha tem pelo menos 8 caracteres
- Verifica se tem letras maiúsculas e minúsculas
- Verifica se tem números
- Verifica se tem caracteres especiais

Também pode gerar uma senha forte automaticamente.

---

### 2. Scanner de Rede
Rode o scanner:
```bash
python network_scanner/scanner.py
```
Digite o IP que deseja escanear (exemplo: `127.0.0.1`) e ele vai mostrar as portas abertas.

📘 **O que esse script faz?**
- Usa a biblioteca `socket` do Python para tentar conectar em várias portas
- Retorna se a porta está aberta ou fechada
- Útil para entender vulnerabilidades de rede

---

### 3. Regras de Firewall (Linux)
No Linux, dê permissão de execução e rode:
```bash
chmod +x firewall_rules/firewall.sh
./firewall_rules/firewall.sh
```
📘 **O que esse script faz?**
- Bloqueia a porta 23 (Telnet, insegura)
- Libera as portas 80 (HTTP) e 443 (HTTPS)
- Mostra as regras aplicadas

> ⚠️ Este script funciona apenas em Linux (Ubuntu/Debian).

---

## 📂 Estrutura do Projeto
```
/SecurityLab
│
├── password_checker/
│   └── password_checker.py
│
├── network_scanner/
│   └── scanner.py
│
├── firewall_rules/
│   └── firewall.sh
│
├── docs/
│   ├── guia_de_uso.md
│   └── checklist_seguranca.pdf
│
└── README.md
```

---

## ✅ Checklist de Boas Práticas
- [x] Usar senhas fortes
- [x] Habilitar autenticação em duas etapas
- [x] Manter o sistema atualizado
- [x] Configurar firewall básico
- [x] Fazer backup regularmente

---

## 🧑‍💻 Próximos Passos (para evoluir o projeto)
- Criar script de criptografia e descriptografia de arquivos
- Implementar um mini IDS (Intrusion Detection System)
- Simular ataques de phishing para treinamento
- Criar um Docker com ambiente vulnerável para estudos

---

## 👨‍🎓 Autor
Projeto criado por **Paulo Trindade** como parte do portfólio em Segurança da Informação e Redes.  
