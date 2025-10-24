from fastapi import FastAPI, HTTPException
from models import ConsultaRequest, ConsultaResponse
from services import procesar_consulta
from database import SessionLocal, Consulta


description = """
🌱 **API de Reforestación – Sistema de Recomendación de Semillas**

Esta API recibe información del terreno y el pH del suelo, analiza el tipo de acidez o alcalinidad, 
y devuelve una recomendación completa sobre:
- 🌿 Tipo de semilla ideal  
- 🌾 Cantidad de semillas necesarias según el área  
- 💧 Recomendaciones de siembra y cuidados  
- 📋 Registro automático de la consulta  

---

### 📘 Cómo ingresar el pH
Puedes hacerlo de dos maneras:

1️⃣ Ingresar el valor exacto (por ejemplo `6.5`).  
2️⃣ O seleccionar un **rango** desde el front:

| Rango de pH | Clasificación |
|--------------|----------------|
| `< 3.5` | Ultra ácido |
| `3.5–4.4` | Extremadamente ácido |
| `4.5–5.0` | Fuertemente ácido |
| `5.1–6.0` | Moderadamente ácido |
| `6.1–6.5` | Ligeramente ácido |
| `6.6–7.3` | Neutro |
| `7.4–7.8` | Ligeramente alcalino |
| `7.9–8.4` | Moderadamente alcalino |
| `> 8.5` | Fuertemente alcalino/sódico |

---

### 🌎 Tipos de suelo disponibles:
- **Arenoso:** suelos ligeros, buena aireación, pero baja retención de agua.  
- **Arcilloso:** retiene agua, pero puede compactarse fácilmente.  
- **Pedregoso:** pobre en nutrientes, requiere abono adicional.  
- **Franco:** mezcla equilibrada de arena, limo y arcilla (el más ideal para cultivo).  
- **Orgánico:** rico en materia vegetal, alta fertilidad natural.  
"""

app = FastAPI(
    title="API Reforestación Inteligente 🌳",
    description=description,
    version="2.0.0"
)


# --- Endpoint raíz ---
@app.get("/", tags=["Inicio"])
def inicio():
    """
    Punto de inicio de la API para verificar su estado.
    """
    return {
        "mensaje": "API de Reforestación activa 🌱",
        "version": "2.0.0",
        "estado": "En funcionamiento ✅"
    }


# --- Endpoint principal de consulta ---
@app.post("/consulta", response_model=ConsultaResponse, tags=["Consultas"])
def crear_consulta(data: ConsultaRequest):
    """
    Procesa una consulta de recomendación de siembra a partir del pH, tipo de suelo y área ingresada.
    """
    resultado = procesar_consulta(data)
    return resultado


# --- Obtener todas las consultas ---
@app.get("/consultas", tags=["Historial"])
def obtener_consultas():
    """
    Devuelve el historial completo de consultas registradas en la base de datos,
    incluyendo las recomendaciones generadas por la API.
    """
    db = SessionLocal()
    consultas = db.query(Consulta).all()
    db.close()
    return [consulta.to_dict() for consulta in consultas]


# --- Obtener consultas por usuario ---
@app.get("/consultas/{usuario_id}", tags=["Historial por usuario"])
def obtener_consultas_por_usuario(usuario_id: str):
    """
    Devuelve todas las consultas realizadas por un usuario específico.
    Si el usuario no tiene registros, devuelve un mensaje informativo.
    """
    db = SessionLocal()
    consultas = db.query(Consulta).filter(Consulta.usuario_id == usuario_id).all()
    db.close()

    if not consultas:
        raise HTTPException(status_code=404, detail=f"No se encontraron consultas para el usuario '{usuario_id}'")

    return [consulta.to_dict() for consulta in consultas]
