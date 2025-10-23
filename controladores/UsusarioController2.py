from db.conexion import supabase


def obtenerProductos():
    data = supabase.table("locales").select("*").execute()
    return data.data

def crearProducto(local:dict):
    result = supabase.table("locales").insert(local.dict()).execute()
    return result.data

    