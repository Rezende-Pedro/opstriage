from typing import Literal
from pydantic import BaseModel, Field

Categoria = Literal["bug", "duvida", "reembolso", "urgente", "pendente"]
Prioridade = Literal["baixa", "media", "alta", "critica"]
Status = Literal["aberto", "em_analise", "resolvido"]


class TicketCreate(BaseModel):
    titulo: str = Field(..., min_length=3, max_length=120)
    descricao: str = Field(..., min_length=5)
    categoria: Categoria = "pendente"
    prioridade: Prioridade = "media"


class TicketResponse(TicketCreate):
    id: int
    status: Status
