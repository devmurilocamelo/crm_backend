from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.usuario import Usuario
from app.schemas.imovel_schema import (
    ImovelCreate,
    ImovelResponse,
    ImovelUpdate,
    ProprietarioCreate,
    ProprietarioResponse,
)
from app.security.auth import get_usuario_atual
from app.services.imovel_service import (
    atualizar_imovel,
    criar_imovel,
    criar_proprietario,
    deletar_imovel,
    listar_imoveis,
    listar_proprietarios,
    obter_imovel,
)

router = APIRouter(tags=["Imoveis"])


# --- Proprietarios ---

@router.get("/proprietarios", response_model=list[ProprietarioResponse])
def get_proprietarios(
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_usuario_atual),
):
    return listar_proprietarios(db)


@router.post("/proprietarios", response_model=ProprietarioResponse, status_code=201)
def post_proprietario(
    dados: ProprietarioCreate,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_usuario_atual),
):
    return criar_proprietario(dados, db)


# --- Imoveis ---

@router.get("/imoveis", response_model=list[ImovelResponse])
def get_imoveis(
    cidade: Optional[str] = Query(None),
    tipo: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_usuario_atual),
):
    return listar_imoveis(db, cidade, tipo, status)


@router.get("/imoveis/{imovel_id}", response_model=ImovelResponse)
def get_imovel(
    imovel_id: int,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_usuario_atual),
):
    return obter_imovel(imovel_id, db)


@router.post("/imoveis", response_model=ImovelResponse, status_code=201)
def post_imovel(
    dados: ImovelCreate,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_usuario_atual),
):
    return criar_imovel(dados, db)


@router.put("/imoveis/{imovel_id}", response_model=ImovelResponse)
def put_imovel(
    imovel_id: int,
    dados: ImovelUpdate,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_usuario_atual),
):
    return atualizar_imovel(imovel_id, dados, db)


@router.delete("/imoveis/{imovel_id}", status_code=204)
def delete_imovel(
    imovel_id: int,
    db: Session = Depends(get_db),
    _: Usuario = Depends(get_usuario_atual),
):
    deletar_imovel(imovel_id, db)
