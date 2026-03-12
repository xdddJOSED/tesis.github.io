from sqlalchemy import func
from flask_sqlalchemy import SQLAlchemy
from pgvector.sqlalchemy import Vector

from config import Config


db = SQLAlchemy()


class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False, unique=True, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    creado_en = db.Column(db.DateTime(timezone=True), server_default=func.now())

    propuestas = db.relationship("Propuesta", back_populates="usuario", cascade="all, delete-orphan")


class Propuesta(db.Model):
    __tablename__ = "propuestas"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)
    tema = db.Column(db.String(255), nullable=False)
    objetivo_general = db.Column(db.Text, nullable=False)
    objetivos_especificos = db.Column(db.Text, nullable=False)
    metodologia = db.Column(db.Text, nullable=False)
    max_similitud = db.Column(db.Float)
    creado_en = db.Column(db.DateTime(timezone=True), server_default=func.now())

    usuario = db.relationship("Usuario", back_populates="propuestas")


class TesisExistente(db.Model):
    __tablename__ = "tesis_existentes"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(255), nullable=False)
    carrera = db.Column(db.String(120), nullable=False)
    resumen = db.Column(db.Text, nullable=False)
    embedding = db.Column(Vector(Config.VECTOR_DIMENSIONS), nullable=False)
    creado_en = db.Column(db.DateTime(timezone=True), server_default=func.now())
