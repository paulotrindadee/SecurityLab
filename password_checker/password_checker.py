"""
Verificador de força de senha.
Regras: mínimo 8 caracteres, ter dígito, maiúscula, minúscula e símbolo.
"""
import re

def check_password_strength(password: str) -> str:
    # Critérios básicos
    length_error = len(password) < 8
    digit_error = re.search(r"\d", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    symbol_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    errors = {
        "tamanho_menor_8": length_error,
        "sem_digito": digit_error,
        "sem_maiuscula": uppercase_error,
        "sem_minuscula": lowercase_error,
        "sem_simbolo": symbol_error,
    }

    if not any(errors.values()):
        return "Senha Forte ✅"

    dicas = []
    if length_error:
        dicas.append("Use pelo menos 8 caracteres")
    if digit_error:
        dicas.append("Inclua pelo menos 1 número")
    if uppercase_error:
        dicas.append("Inclua pelo menos 1 letra MAIÚSCULA")
    if lowercase_error:
        dicas.append("Inclua pelo menos 1 letra minúscula")
    if symbol_error:
        dicas.append("Inclua pelo menos 1 símbolo (!@#...)")

    return "Senha Fraca ❌. Dicas: " + "; ".join(dicas)

if __name__ == "__main__":
    senha = input("Digite uma senha para verificar: ")
    print(check_password_strength(senha))
