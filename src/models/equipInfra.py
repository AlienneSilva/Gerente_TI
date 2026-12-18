import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from src.app import db


class EquipamentoInfra(db.Model):
    __tablename__ = "equipamentos_infra"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True)
    tipo: Mapped[str] = mapped_column(sa.String(30), nullable=False)
    ip_interno: Mapped[str | None] = mapped_column(sa.String(45), nullable=True)
    ip_externo: Mapped[str | None] = mapped_column(sa.String(45), nullable=True)
    porta: Mapped[int | None] = mapped_column(sa.Integer, nullable=True)
    usuario: Mapped[str] = mapped_column(sa.String(30), nullable=False)
    senha_cifrada: Mapped[str | None] = mapped_column(sa.String(512), nullable=True)

    # Localidade simples (sem tabela nova por enquanto)
    local_descricao: Mapped[str | None] = mapped_column(sa.String(150), nullable=True)

    # Auditoria simples (quem cadastrou)
    created_by_admin_id: Mapped[int | None] = mapped_column(
        sa.Integer,
        sa.ForeignKey("admins.id"),
        nullable=True,
    )

    def __repr__(self) -> str:
        return f"EquipamentoInfra(id={self.id!r}, tipo={self.tipo!r}, usuario={self.usuario!r})"
