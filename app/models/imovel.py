import enum

from sqlalchemy import Column, Enum, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.database import Base


class TipoImovel(str, enum.Enum):
    casa = "casa"
    apartamento = "apartamento"
    terreno = "terreno"
    comercial = "comercial"


class StatusImovel(str, enum.Enum):
    disponivel = "disponivel"
    vendido = "vendido"
    alugado = "alugado"


class Imovel(Base):
    __tablename__ = "imoveis"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    descricao = Column(String)
    tipo = Column(Enum(TipoImovel), nullable=False)
    status = Column(Enum(StatusImovel), default=StatusImovel.disponivel)
    endereco = Column(String, nullable=False)
    cidade = Column(String, nullable=False)
    estado = Column(String, nullable=False)
    preco = Column(Float, nullable=False)
    area_m2 = Column(Float)
    quartos = Column(Integer)
    banheiros = Column(Integer)
    vagas = Column(Integer)
    proprietario_id = Column(Integer, ForeignKey("proprietarios.id"))

    proprietario = relationship("Proprietario", back_populates="imoveis")
