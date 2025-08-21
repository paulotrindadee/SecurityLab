"""
Gerador de senhas seguras usando 'secrets' (criptograficamente seguro).
"""
import secrets
import string

def generate_password(length: int = 16) -> str:
    if length < 8:
        raise ValueError("Use pelo menos 8 caracteres para segurança básica.")
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.?/"
    # Garante que a senha tenha pelo menos um de cada tipo
    while True:
        pwd = ''.join(secrets.choice(alphabet) for _ in range(length))
        if (any(c.islower() for c in pwd)
            and any(c.isupper() for c in pwd)
            and any(c.isdigit() for c in pwd)
            and any(c in "!@#$%^&*()_+-=[]{}|;:,.?/" for c in pwd)):
            return pwd

if __name__ == "__main__":
    print("Senha gerada:", generate_password(16))
