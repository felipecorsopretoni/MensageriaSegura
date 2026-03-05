# modelos/mensagem.py
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class Mensagem:
    remetente: str
    destinatario: str
    texto: str
    status: str = "unread"   # "unread" ou "read"
    criado_em: datetime = datetime.utcnow()
    lido_em: Optional[datetime] = None
