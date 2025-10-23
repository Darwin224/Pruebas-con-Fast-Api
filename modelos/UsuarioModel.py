from pydantic import BaseModel

class locales(BaseModel):
    id: int 
    nombre: str
    ubicacion: str