from pydantic import BaseModel, Field
from typing import List, Optional

class Experiencia(BaseModel):
    empresa: str = Field(description="Nome da empresa onde trabalhou")
    cargo: str = Field(description="Cargo ocupado")
    periodo: str = Field(description="Duração ou datas de início e fim")
    resumo_conquistas: List[str] = Field(description="Lista de resultados e conquistas principais")

class CurriculoPadronizado(BaseModel):
    nome: str = Field(description="Nome completo do candidato")
    email: str = Field(description="Endereço de e-mail de contato")
    linkedin: Optional[str] = Field(None, description="URL do perfil do LinkedIn, se disponível")
    habilidades_tecnicas: List[str] = Field(description="Lista de tecnologias e hard skills mencionadas")
    experiencias: List[Experiencia] = Field(description="Lista detalhada de experiências profissionais")
    resumo_ats: str = Field(description="Resumo profissional otimizado com palavras-chave estratégicas para ATS")