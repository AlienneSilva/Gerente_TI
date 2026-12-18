from dataclasses import dataclass


@dataclass(slots=True)
class UsuarioCreateSchema:
    equipamento_id: int
    nome: str
    email_corp: str
    numero: str
    setor: str
    funcao: str
    email_celular: str | None = None
    data_inclusao: str | None = None

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.equipamento_id <= 0:
            errors.append("Equipamento vinculado é obrigatório.")
        if not self.nome.strip():
            errors.append("Nome do usuário é obrigatório.")
        if not self.email_corp.strip():
            errors.append("E-mail corporativo é obrigatório.")
        if not self.numero.strip():
            errors.append("Número/ramal é obrigatório.")
        if not self.setor.strip():
            errors.append("Setor é obrigatório.")
        if not self.funcao.strip():
            errors.append("Função é obrigatória.")
        return errors
