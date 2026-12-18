import datetime as dt
import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from src.app import db


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True)
    equipamento_id: Mapped[int] = mapped_column(
        sa.Integer,
        sa.ForeignKey("equipamentos.id"),
        nullable=False,
    )
    nome: Mapped[str] = mapped_column(sa.String(150), nullable=False)
    email_celular: Mapped[str | None] = mapped_column(sa.String(150), nullable=True)
    email_corp: Mapped[str] = mapped_column(sa.String(150), nullable=False)
    numero: Mapped[str] = mapped_column(sa.String(150), nullable=False)
    setor: Mapped[str] = mapped_column(sa.String(150), nullable=False)
    funcao: Mapped[str] = mapped_column(sa.String(150), nullable=False)
    data_inclusao: Mapped[dt.date | None] = mapped_column(sa.Date, nullable=True)
    created_by_admin_id: Mapped[int | None] = mapped_column(
        sa.Integer,
        sa.ForeignKey("admins.id"),
        nullable=True,
    )

    def __repr__(self) -> str:
        return f"Usuario(id={self.id!r}, nome={self.nome!r}, equipamento_id={self.equipamento_id!r})"
