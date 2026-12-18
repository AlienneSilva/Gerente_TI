from dataclasses import dataclass


@dataclass(slots=True)
class AdminCreateSchema:
    nome: str
    usuario: str
    senha: str

    def validate(self) -> list[str]:
        errors: list[str] = []
        if not self.nome.strip():
            errors.append("Nome do administrador é obrigatório.")
        if not self.usuario.strip():
            errors.append("Usuário é obrigatório.")
        if not self.senha or len(self.senha) < 6:
            errors.append("Senha é obrigatória e deve ter ao menos 6 caracteres.")
        return errors