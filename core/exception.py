from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

# Tu diccionario de mensajes se queda igual
MENSAJE_ERROR = {
    "multiplicar1_1_10": {
        "num1": {
            "less_than_equal": "El primer parametro debe ser menor o igual a 10",
            "greater_than_equal": "El primer parametro debe ser mayor o igual a 1",
            "missing": "El primer parametro es obligatorio"
        },
        "num2": {
            "less_than_equal": "El segundo parametro debe ser menor o igual a 10",
            "greater_than_equal": "El segundo parametro debe ser mayor o igual a 1",
            "int_parsing": "El segundo parametro debe ser un numero entero",
            "missing": "El segundo parametro es obligatorio"
        }
    }
}

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errores = []
    route_obj = request.scope.get("route")
    ruta = getattr(route_obj, "name", None)

    for error in exc.errors():
        # CORRECCIÓN: Se usan corchetes para acceder al diccionario del error
        campo = error["loc"][-1] 
        tipo = error["type"]

        ruta_dicc = MENSAJE_ERROR.get(ruta, {})
        campo_dicc = ruta_dicc.get(campo, {})  
        
        # Buscamos el mensaje personalizado, si no existe, usamos el de Pydantic
        mensaje_dicc = campo_dicc.get(tipo, error.get("msg"))
        errores.append(mensaje_dicc)  

    return JSONResponse(
        status_code=422,
        content={
            "error": "Datos inválidos",
            "detalles": errores
        }
    )