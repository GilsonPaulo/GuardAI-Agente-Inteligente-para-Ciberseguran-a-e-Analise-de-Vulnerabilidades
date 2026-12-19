from contextlib import closing
import hashlib
import hmac
import sqlite3

DB_PATH = "banco_de_dados.db"
ITERATIONS = 260_000  # Para produção, prefira bibliotecas dedicadas como argon2-cffi ou bcrypt


def gerar_hash_senha(senha: str, salt: bytes) -> str:
    chave = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERATIONS)
    return chave.hex()


def verificar_senha(senha_digitada: str, registro_salvo: str) -> bool:
    """Espera o valor salvo no banco no formato '<salt_hex>:<hash_hex>'."""
    if not isinstance(registro_salvo, str) or ":" not in registro_salvo:
        return False
    salt_hex, hash_salvo_hex = registro_salvo.split(":", 1)
    try:
        hash_calculado_hex = gerar_hash_senha(senha_digitada, bytes.fromhex(salt_hex))
    except ValueError:
        return False
    return hmac.compare_digest(hash_calculado_hex, hash_salvo_hex)


def fazer_login(usuario: str, senha: str) -> str:
    if not usuario or not senha:
        return "Acesso Negado."

    with closing(sqlite3.connect(DB_PATH)) as conexao:
        cursor = conexao.cursor()
        # Query parametrizada: "?" trata a entrada apenas como dado, nunca como SQL
        cursor.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        resultado = cursor.fetchone()

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"

    # Mesma mensagem para usuário inexistente ou senha errada (evita descobrir quais contas existem)
    return "Acesso Negado."