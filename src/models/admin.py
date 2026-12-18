import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from src.app import db


class Admin(db.Model):
    __tablename__ = "admins"

    id: Mapped[int] = mapped_column(sa.Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(sa.String(120), nullable=False)
    usuario: Mapped[str] = mapped_column(sa.String(80), unique=True, nullable=False)
    senha_hash: Mapped[str] = mapped_column(sa.String(256), nullable=False)

    def __repr__(self) -> str:
        return f"Admin(id={self.id!r}, usuario={self.usuario!r})"
