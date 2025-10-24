import json
from typing import List
from models import ConsultaRequest, ConsultaResponse
from database import SessionLocal, Consulta


def determinar_rango_ph(ph: float) -> str:
    """Clasifica el pH en un rango descriptivo."""
    if ph < 3.5:
        return "Ultra ácido (<3.5)"
    if 3.5 <= ph <= 4.4:
        return "Extremadamente ácido (3.5–4.4)"
    if 4.5 <= ph <= 5.0:
        return "Fuertemente ácido (4.5–5.0)"
    if 5.1 <= ph <= 6.0:
        return "Moderadamente ácido (5.1–6.0)"
    if 6.1 <= ph <= 6.5:
        return "Ligeramente ácido (6.1–6.5)"
    if 6.6 <= ph <= 7.3:
        return "Neutro (6.6–7.3)"
    if 7.4 <= ph <= 7.8:
        return "Ligeramente alcalino (7.4–7.8)"
    if 7.9 <= ph <= 8.4:
        return "Moderadamente alcalino (7.9–8.4)"
    return "Fuertemente alcalino/sódico (>8.5)"


def generar_recomendaciones(ph_rango: str, tipo_suelo: str) -> List[str]:
    """Crea las recomendaciones en base al pH y tipo de suelo."""
    base = [
        "Verificar que el terreno tenga buen drenaje.",
        "Evitar zonas con exceso de agua o encharcamiento.",
        "Mantener una distancia de 2 metros entre semillas.",
        "Regar en la mañana o al atardecer.",
        "Revisar periódicamente el pH del suelo."
    ]

    base.append(f"El rango de pH detectado es: {ph_rango}")
    base.append(f"El tipo de suelo identificado es: {tipo_suelo}")

    # Añadimos recomendaciones específicas por tipo de suelo
    if tipo_suelo.lower() == "arenoso":
        base.append("El suelo arenoso necesita riego frecuente y materia orgánica para retener humedad.")
    elif tipo_suelo.lower() == "arcilloso":
        base.append("Evita compactar el suelo arcilloso y mejora el drenaje con arena o compost.")
    elif tipo_suelo.lower() == "pedregoso":
        base.append("Añade tierra fértil o compost, ya que el suelo pedregoso suele ser pobre en nutrientes.")
    elif tipo_suelo.lower() == "franco":
        base.append("El suelo franco es ideal: solo asegúrate de mantener un riego equilibrado.")
    elif tipo_suelo.lower() == "orgánico":
        base.append("Excelente suelo, solo controla la humedad y evita exceso de materia vegetal.")

    return base


def procesar_consulta(data: ConsultaRequest) -> ConsultaResponse:
    """Procesa la consulta completa y la guarda en la base de datos."""
    ph = data.ph_valor
    ph_rango = determinar_rango_ph(ph)

    if ph < 4.5:
        tipo = "Guamo"
    elif 4.5 <= ph <= 6.5:
        tipo = "Aguacatillo"
    elif 6.6 <= ph <= 7.5:
        tipo = "Cedro"
    else:
        tipo = "Nogal"

    cantidad = max(1, int(data.metros_cuadrados / 2))
    recomendaciones = generar_recomendaciones(ph_rango, data.tipo_suelo)

    mensaje = (
        f"Para un terreno de {data.metros_cuadrados} m² con suelo {data.tipo_suelo} "
        f"y un pH de {ph} ({ph_rango}), se recomienda sembrar {tipo} ({cantidad} semillas)."
    )

    db = SessionLocal()
    try:
        nueva_consulta = Consulta(
            usuario_id=data.usuario_id,
            ph_valor=ph,
            metros_cuadrados=data.metros_cuadrados,
            tipo_suelo=data.tipo_suelo,
            tipo_semilla=tipo,
            cantidad_semillas=cantidad,
            recomendaciones=json.dumps(recomendaciones)
        )
        db.add(nueva_consulta)
        db.commit()
        db.refresh(nueva_consulta)
    finally:
        db.close()

    return ConsultaResponse(
        id_consulta=nueva_consulta.id_consulta,
        tipo_semilla=tipo,
        cantidad_semillas=cantidad,
        recomendaciones=recomendaciones,
        mensaje=mensaje
    )
