from pydantic import BaseModel
from typing import List


class ConsultaRequest(BaseModel):
    usuario_id: str
    ph_valor: float
    metros_cuadrados: float
    tipo_suelo: str


class ConsultaResponse(BaseModel):
    id_consulta: int
    tipo_semilla: str
    cantidad_semillas: int
    recomendaciones: List[str]
    mensaje: str
