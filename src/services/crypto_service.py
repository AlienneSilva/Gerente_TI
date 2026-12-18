import os
from cryptography.fernet import Fernet


class InfraCryptoError(RuntimeError):
    pass


def _get_fernet() -> Fernet:
    key = os.getenv("INFRA_ENCRYPTION_KEY", "").strip()
    if not key:
        raise InfraCryptoError("INFRA_ENCRYPTION_KEY não configurada no .env.")
    return Fernet(key.encode("utf-8"))


def encrypt_secret(plain_text: str | None) -> str | None:
    if not plain_text:
        return None
    token = _get_fernet().encrypt(plain_text.encode("utf-8"))
    return token.decode("utf-8")


def decrypt_secret(cipher_text: str | None) -> str | None:
    if not cipher_text:
        return None
    plain = _get_fernet().decrypt(cipher_text.encode("utf-8"))
    return plain.decode("utf-8")