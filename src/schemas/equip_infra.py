from dataclasses import dataclass

TIPOS_INFRA_NORMALIZADOS = {"impressora", "switch", "servidor", "gateway", "dvr"}


@dataclass(slots=True)
class EquipamentoInfraCreateSchema:
    tipo: str
    usuario: str | None = None
    senha: str | None = None
    ip_interno: str | None = None
    ip_externo: str | None = None
    porta: int | None = None
    local_descricao: str | None = None

    def validate(self) -> list[str]:
        errors: list[str] = []

        tipo_norm = self.tipo.strip().lower()
        if tipo_norm not in TIPOS_INFRA_NORMALIZADOS:
            errors.append("Tipo de equipamento de infraestrutura inválido.")

        if self.porta is not None and not (1 <= self.porta <= 65535):
            errors.append("Porta deve estar entre 1 e 65535.")

        if not ((self.ip_interno and self.ip_interno.strip()) or (self.ip_externo and self.ip_externo.strip())):
            errors.append("Informe ao menos um IP (interno ou externo).")

        return errors
