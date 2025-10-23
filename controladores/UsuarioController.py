
class UsuarioController:

    def hola(self, h):
        return f"hola {h}"

    def saludar(self,a: str):
        saludo="hola"+a
        return saludo

    def crearUsuario(self, name: str):
        return f"Usuario {name} creado exitosamente"