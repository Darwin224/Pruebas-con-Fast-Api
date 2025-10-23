from controladores.UsuarioController import UsuarioController
from controladores import modelos

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


from pydantic import BaseModel
from Router import usuarios

#a = UsuarioController()
# k= nombre
# print("escribe")
# b=k

# print(a.hola(b))



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Podés restringir esto a ["http://localhost:3000"] si querés
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(usuarios.router, prefix="/usuarios")

