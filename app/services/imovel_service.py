from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.imovel import Imovel
from app.models.proprietario import Proprietario
from app.schemas.imovel_schema import ImovelCreate, ImovelUpdate, ProprietarioCreate


# --- Proprietarios ---

def listar_proprietarios(db: Session):
    return db.query(Proprietario).all()


def criar_proprietario(dados: ProprietarioCreate, db: Session):
    prop = Proprietario(**dados.model_dump())
    db.add(prop)
    db.commit()
    db.refresh(prop)
    return prop


# --- Imoveis ---

def listar_imoveis(
    db: Session,
    cidade: str | None = None,
    tipo: str | None = None,
    status_filtro: str | None = None,
):
    q = db.query(Imovel)
    if cidade:
        q = q.filter(Imovel.cidade.ilike(f"%{cidade}%"))
    if tipo:
        q = q.filter(Imovel.tipo == tipo)
    if status_filtro:
        q = q.filter(Imovel.status == status_filtro)
    return q.all()


def obter_imovel(imovel_id: int, db: Session):
    imovel = db.query(Imovel).get(imovel_id)
    if not imovel:
        raise HTTPException(status_code=404, detail="Imovel nao encontrado")
    return imovel


def criar_imovel(dados: ImovelCreate, db: Session):
    imovel = Imovel(**dados.model_dump())
    db.add(imovel)
    db.commit()
    db.refresh(imovel)
    return imovel


def atualizar_imovel(imovel_id: int, dados: ImovelUpdate, db: Session):
    imovel = obter_imovel(imovel_id, db)
    for campo, valor in dados.model_dump(exclude_unset=True).items():
        setattr(imovel, campo, valor)
    db.commit()
    db.refresh(imovel)
    return imovel


def deletar_imovel(imovel_id: int, db: Session):
    imovel = obter_imovel(imovel_id, db)
    db.delete(imovel)
    db.commit()
