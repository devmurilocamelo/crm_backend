from pydantic import BaseModel
from typing import Optional


# --- Usuario ---

class UsuarioCreate(BaseModel):
    nome: str
    email: str
    senha: str


class UsuarioResponse(BaseModel):
    id: int
    nome: str
    email: str
    ativo: bool
    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# --- Proprietario ---

class ProprietarioBase(BaseModel):
    nome: str
    cpf: str
    telefone: Optional[str] = None
    email: Optional[str] = None


class ProprietarioCreate(ProprietarioBase):
    pass


class ProprietarioResponse(ProprietarioBase):
    id: int
    model_config = {"from_attributes": True}


# --- Imovel ---

class ImovelBase(BaseModel):
    titulo: str
    descricao: Optional[str] = None
    tipo: str
    status: Optional[str] = "disponivel"
    endereco: str
    cidade: str
    estado: str
    preco: float
    area_m2: Optional[float] = None
    quartos: Optional[int] = None
    banheiros: Optional[int] = None
    vagas: Optional[int] = None
    proprietario_id: Optional[int] = None


class ImovelCreate(ImovelBase):
    pass


class ImovelUpdate(BaseModel):
    titulo: Optional[str] = None
    descricao: Optional[str] = None
    tipo: Optional[str] = None
    status: Optional[str] = None
    endereco: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    preco: Optional[float] = None
    area_m2: Optional[float] = None
    quartos: Optional[int] = None
    banheiros: Optional[int] = None
    vagas: Optional[int] = None
    proprietario_id: Optional[int] = None


class ImovelResponse(ImovelBase):
    id: int
    proprietario: Optional[ProprietarioResponse] = None
    model_config = {"from_attributes": True}
