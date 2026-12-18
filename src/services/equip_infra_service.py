from sqlalchemy import select

from src.extensions import db
from src.models import EquipamentoInfra
from src.schemas import EquipamentoInfraCreateSchema
from src.services.crypto_service import decrypt_secret, encrypt_secret


def create_equipamento_infra(data: EquipamentoInfraCreateSchema) -> tuple[EquipamentoInfra | None, list[str]]:
    errors = data.validate()
    if errors:
        return None, errors

    equip = EquipamentoInfra(
        tipo=data.tipo.strip().lower(),
        usuario=data.usuario.strip() if data.usuario else None,
        senha_cifrada=encrypt_secret(data.senha),
        ip_interno=data.ip_interno.strip() if data.ip_interno else None,
        ip_externo=data.ip_externo.strip() if data.ip_externo else None,
        porta=data.porta,
        local_descricao=data.local_descricao.strip() if data.local_descricao else None,
    )

    db.session.add(equip)
    db.session.commit()
    return equip, []


def list_equipamentos_infra() -> list[EquipamentoInfra]:
    stmt = select(EquipamentoInfra).order_by(EquipamentoInfra.id.desc())
    return list(db.session.scalars(stmt).all())


def get_equipamento_infra(equip_id: int) -> EquipamentoInfra | None:
    return db.session.get(EquipamentoInfra, equip_id)


def reveal_senha_infra(equip_id: int) -> str | None:
    equip = db.session.get(EquipamentoInfra, equip_id)
    if not equip:
        return None
    return decrypt_secret(equip.senha_cifrada)
