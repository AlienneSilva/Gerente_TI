from dataclasses import dataclass

TIPOS_EQUIP_NORMALIZADOS = {"celular", "computador", "notebook"}


@dataclass(slots=True)
class EquipamentoCreateSchema:
    tipo: str
    numero_serie: str
    marca_modelo: str
    data_compra: str | None = None
    configuracao: str | None = None
    mac: str | None = None
    imei: str | None = None

    def validate(self) -> list[str]:
        errors: list[str] = []
        tipo_norm = self.tipo.strip().lower()
        if tipo_norm not in TIPOS_EQUIP_NORMALIZADOS:
            errors.append("Tipo de equipamento inválido.")
        if not self.numero_serie.strip():
            errors.append("Número de série é obrigatório.")
        if not self.marca_modelo.strip():
            errors.append("Marca/modelo é obrigatório.")
        return errors
