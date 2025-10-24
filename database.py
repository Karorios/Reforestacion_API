from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import json

DATABASE_URL = "sqlite:///./reforestacion.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

Base = declarative_base()

class Consulta(Base):
    __tablename__ = "consultas"

    id_consulta = Column(Integer, primary_key=True, index=True, autoincrement=True)
    usuario_id = Column(String, index=True)
    ph_valor = Column(Float)
    metros_cuadrados = Column(Float)
    tipo_suelo = Column(String)  # 🔹 Nuevo campo
    tipo_semilla = Column(String)
    cantidad_semillas = Column(Integer)
    recomendaciones = Column(Text)
    fecha_consulta = Column(DateTime, default=datetime.now)

    def to_dict(self):
        """Convierte el objeto SQLAlchemy a diccionario JSON-friendly."""
        return {
            "id_consulta": self.id_consulta,
            "usuario_id": self.usuario_id,
            "ph_valor": self.ph_valor,
            "metros_cuadrados": self.metros_cuadrados,
            "tipo_suelo": self.tipo_suelo,
            "tipo_semilla": self.tipo_semilla,
            "cantidad_semillas": self.cantidad_semillas,
            "recomendaciones": json.loads(self.recomendaciones) if self.recomendaciones else [],
            "fecha_consulta": self.fecha_consulta.strftime("%d-%m-%Y")  # formato día-mes-año
        }

Base.metadata.create_all(bind=engine)
