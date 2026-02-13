from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Paciente(BaseModel):
    nombre:str
    edad: int
    diagnostico:str
    tratamiento_actual:str

class Citas(BaseModel):
    fecha:str
    hora:str
    nombre_paciente:str
    motivo:str

class Inventario(BaseModel):
    medicamento:str
    cantidad_disponible:int
    fecha_caducidad:str

pacientes: List [Paciente] = []
citas: list [Citas] = []
inventarios: list [Inventario] = []

@app.post("/pacientes/")
def crear_paciente(paciente: Paciente):
    pacientes.append(paciente)
    return {"msg": "Paciente agregado", "paciente": paciente}

@app.get("/pacientes/")
def mostrar_pacientes():
    return pacientes

@app.put("/pacientes/{nombre}")
def actualizar_paciente(nombre: str, paciente: Paciente):
    for i, p in enumerate(pacientes):
        if p.nombre == nombre:
            pacientes[i] = paciente
            return {"msg": "Paciente actualizado", "paciente": paciente}
    return {"msg": "Paciente no encontrado"}

@app.delete("/pacientes/{nombre}")
def eliminar_paciente(nombre: str):
    for i, p in enumerate(pacientes):
        if p.nombre == nombre:
            pacientes.pop(i)
            return {"msg": "Paciente eliminado"}
    return {"msg": "Paciente no encontrado"}

@app.post("/citas/")
def crear_cita(cita: Citas):
    citas.append(cita)
    return {"msg": "Cita agregada", "cita": cita}

@app.get("/citas/")
def mostrar_citas():
    return citas

@app.put("/citas/{nombre_paciente}")
def actualizar_cita(nombre_paciente: str, cita: Citas):
    for i, c in enumerate(citas):
        if c.nombre_paciente == nombre_paciente:
            citas[i] = cita
            return {"msg": "Cita actualizada", "cita": cita}
    return {"msg": "Cita no encontrada"}

@app.delete("/citas/{nombre_paciente}")
def eliminar_cita(nombre_paciente: str):
    for i, c in enumerate(citas):
        if c.nombre_paciente == nombre_paciente:
            citas.pop(i)
            return {"msg": "Cita eliminada"}
    return {"msg": "Cita no encontrada"}

@app.post("/inventario/")
def crear_inventario(inventario: Inventario):
    inventarios.append(inventario)
    return {"msg": "Inventario agregado", "inventario": inventario}

@app.get("/inventario/")
def mostrar_inventario():
    return inventarios

@app.put("/inventario/{medicamento}")
def actualizar_inventario(medicamento: str, inventario: Inventario):
    for i, inv in enumerate(inventarios):
        if inv.medicamento == medicamento:
            inventarios[i] = inventario
            return {"msg": "Inventario actualizado", "inventario": inventario}
    return {"msg": "Inventario no encontrado"}

@app.delete("/inventario/{medicamento}")
def eliminar_inventario(medicamento: str):
    for i, inv in enumerate(inventarios):
        if inv.medicamento == medicamento:
            inventarios.pop(i)
            return {"msg": "Inventario eliminado"}
    return {"msg": "Inventario no encontrado"}