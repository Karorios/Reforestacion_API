from database import Base, engine

print("Eliminando tabla antigua...")
Base.metadata.drop_all(bind=engine)

print("Creando nueva tabla...")
Base.metadata.create_all(bind=engine)

print("✅ Base de datos actualizada correctamente con todas las columnas.")
