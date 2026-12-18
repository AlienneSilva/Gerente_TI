import datetime as dt
import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from src.app import db


class Equipamento(db.Model):
    __tablename__ = "equipamentos"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True)
    tipo: Mapped[str] = mapped_column(sa.String(30), nullable=False)
    data_compra: Mapped[dt.date | None] = mapped_column(sa.Date, nullable=True)
    numero_serie: Mapped[str] = mapped_column(sa.String(120), unique=True, nullable=False)
    marca_modelo: Mapped[str] = mapped_column(sa.String(150), nullable=False)
    configuracao: Mapped[str | None] = mapped_column(sa.Text, nullable=True)
    mac: Mapped[str | None] = mapped_column(sa.String(32), nullable=True)
    imei: Mapped[str | None] = mapped_column(sa.String(32), nullable=True)
    created_by_admin_id: Mapped[int | None] = mapped_column(
        sa.Integer,
        sa.ForeignKey("admins.id"),
        nullable=True,
    )

    def __repr__(self) -> str:
        return f"Equipamento(id={self.id!r}, tipo={self.tipo!r}, numero_serie={self.numero_serie!r})"
