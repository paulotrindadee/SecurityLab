# 🚀 Tutorial Completo — Do zero ao GitHub (Windows/macOS/Linux)

Este guia te leva do zero até publicar o projeto **SecurityLab** no GitHub.

---
## 1) Instalar Python 3

### Windows (PowerShell)
```powershell
winget install --id Python.Python.3.12 -e
python --version
python -m pip --version
python -m pip install --upgrade pip
```

> Se `winget` não estiver disponível, baixe no site python.org e marque **Add python to PATH** na instalação.

### Ubuntu/Debian
```bash
sudo apt update
sudo apt install -y python3 python3-pip
python3 --version
pip3 --version
```

### macOS (Homebrew)
```bash
brew install python
python3 --version
pip3 --version
```

---
## 2) Instalar o VS Code e extensões

### Instalar VS Code
- Windows: `winget install --id Microsoft.VisualStudioCode -e`
- Ubuntu: `sudo snap install code --classic` (ou baixe do site)
- macOS: `brew install --cask visual-studio-code`

### Extensões recomendadas (Ctrl/Cmd + Shift + X e pesquise):
- **Python** (ms-python.python)
- **Pylance** (ms-python.vscode-pylance)
- **GitLens** (eamodio.gitlens)
- **Markdown All in One** (yzhang.markdown-all-in-one)
- **ShellCheck** (timonwong.shellcheck)
- **Code Spell Checker** (streetsidesoftware.code-spell-checker)

---
## 3) Abrir o projeto no VS Code
1. Baixe o arquivo ZIP do projeto.
2. Extraia e abra a pasta **SecurityLab** no VS Code (`File > Open Folder`).

> Dica: o projeto não usa bibliotecas externas, então não precisa criar `venv` agora.

---
## 4) Rodar cada parte

### 4.1 Password Checker
```bash
cd password_checker
python3 password_checker.py
```
Digite uma senha e veja a avaliação.

### 4.2 Password Generator
```bash
cd password_checker
python3 password_generator.py
```
Uma senha aleatória e segura será exibida.

### 4.3 Network Scanner (uso ético apenas)
```bash
cd network_scanner
python3 scanner.py
```
Informe IP ou domínio. Ex.: `127.0.0.1` para testar sua própria máquina.

### 4.4 Firewall (somente Linux/Ubuntu)
```bash
cd firewall_rules
chmod +x firewall.sh
./firewall.sh
sudo ufw status verbose
```

> Se o UFW não estiver instalado: `sudo apt install -y ufw` e ative com cuidado: `sudo ufw enable`.

**Windows (opcional)** — Regras de firewall via PowerShell (execute como Admin):
```powershell
New-NetFirewallRule -DisplayName "Block Telnet" -Direction Inbound -Action Block -Protocol TCP -LocalPort 23
New-NetFirewallRule -DisplayName "Allow HTTP"  -Direction Inbound -Action Allow -Protocol TCP -LocalPort 80
New-NetFirewallRule -DisplayName "Allow HTTPS" -Direction Inbound -Action Allow -Protocol TCP -LocalPort 443
```

---
## 5) Git e GitHub

### 5.1 Instalar Git
- Windows: `winget install --id Git.Git -e`
- Ubuntu/Debian: `sudo apt install -y git`
- macOS: `brew install git`

### 5.2 Configurar Git (uma vez só)
```bash
git config --global user.name "Seu Nome"
git config --global user.email "seuemail@exemplo.com"
git config --global init.defaultBranch main
```

### 5.3 Publicar no GitHub (jeito simples)
1. Crie um repositório vazio no GitHub chamado **SecurityLab**.
2. No terminal dentro da pasta do projeto:
```bash
git init
git add .
git commit -m "Initial commit: SecurityLab"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/SecurityLab.git
git push -u origin main
```

---
## 6) O que cada arquivo faz (visão rápida)
- `password_checker/password_checker.py`: avalia a força de uma senha usando regras e regex.
- `password_checker/password_generator.py`: gera senhas seguras (usa `secrets`).
- `network_scanner/scanner.py`: varre portas TCP e mostra as abertas.
- `firewall_rules/firewall.sh`: aplica regras básicas no UFW (Linux).
- `docs/guia_de_uso.md`: comandos para rodar.
- `docs/checklist_seguranca.md`: boas práticas essenciais.

---
## 7) Dicas para seu portfólio
- Suba prints no README (pastinha `docs/img/`).
- Escreva sobre **decisões técnicas** e **limitações**.
- Abra **issues** com próximos passos e marque como `good first issue`.
