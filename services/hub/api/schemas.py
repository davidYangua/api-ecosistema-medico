from typing import Literal

from pydantic import BaseModel, Field


class PreferenciasVoz(BaseModel):
    velocidad: float = Field(ge=0.5, le=2.0)
    tono: Literal["calido", "neutro"]


class Residente(BaseModel):
    id: str
    nombre: str
    edad: int
    habitacion: str
    preferencias_voz: PreferenciasVoz
    activo: bool = True


class Usuario(BaseModel):
    id: str
    nombre: str
    email: str
    rol: Literal["residente", "cuidador", "familiar", "administrador"]
    residentes_asignados_ids: list[str]


class EventoAgenda(BaseModel):
    id: str
    residente_id: str
    titulo: str
    categoria: Literal["medicacion", "actividad", "cita", "hidratacion"]
    hora_programada: str
    dosis: str | None = None
    completado: bool = False


class Alerta(BaseModel):
    id: str
    residente_id: str
    tipo: Literal["sos", "caida", "medicacion_omitida", "signo_anomalo", "inactividad"]
    severidad: Literal["baja", "media", "alta", "critica"]
    estado: Literal["activa", "atendida", "resuelta"] = "activa"
    mensaje: str
    creada_en: str


class AlertaCrear(BaseModel):
    residente_id: str
    tipo: Literal["sos", "caida", "medicacion_omitida", "signo_anomalo", "inactividad"]
    severidad: Literal["baja", "media", "alta", "critica"]
    mensaje: str


class SignoVital(BaseModel):
    id: str
    residente_id: str
    frecuencia_cardiaca_bpm: int
    presion_sistolica: int
    presion_diastolica: int
    saturacion_oxigeno: int
    temperatura_c: float
    registrado_en: str


class EvaluacionTest(BaseModel):
    id: str
    residente_id: str
    tipo_test: Literal["GDS-15", "Pfeiffer"]
    puntaje: int
    puntaje_maximo: int
    interpretacion: str
    realizado_en: str


class Dispositivo(BaseModel):
    id: str
    nombre: str
    tipo: Literal["tablet", "sensor_presencia", "luz_inteligente", "robot_humanoide"]
    ubicacion: str
    en_linea: bool
    bateria_porcentaje: int | None = None
    ultima_conexion: str


class Consentimiento(BaseModel):
    id: str
    residente_id: str
    otorgado_por_usuario_id: str
    alcance: Literal[
        "monitoreo_vital",
        "asistente_voz",
        "evaluaciones_cognitivas",
        "notificaciones_familia",
    ]
    otorgado: bool
    actualizado_en: str