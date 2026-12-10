import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from api.schemas import (
    Alerta,
    AlertaCrear,
    Consentimiento,
    Dispositivo,
    EvaluacionTest,
    EventoAgenda,
    Residente,
    SignoVital,
    Usuario,
)

ROOT = Path(__file__).resolve().parents[3]
FIXTURES_PATH = ROOT / "packages" / "contratos" / "fixtures" / "datos_prueba.json"


def _cargar_datos_sinteticos() -> dict[str, list[dict[str, Any]]]:
    raw = json.loads(FIXTURES_PATH.read_text(encoding="utf-8"))
    return {
        "residentes": list(raw.get("residentes", [])),
        "usuarios": list(raw.get("usuarios", [])),
        "agenda": list(raw.get("agenda", [])),
        "alertas": list(raw.get("alertas", [])),
        "signos_vitales": list(raw.get("signos_vitales", [])),
        "tests": list(raw.get("tests", [])),
        "dispositivos": list(raw.get("dispositivos", [])),
        "consentimientos": list(raw.get("consentimientos", [])),
    }


class GestorWebSocket:
    def __init__(self) -> None:
        self.conexiones: list[WebSocket] = []

    async def conectar(self, websocket: WebSocket) -> None:
        await websocket.accept()
        self.conexiones.append(websocket)

    def desconectar(self, websocket: WebSocket) -> None:
        if websocket in self.conexiones:
            self.conexiones.remove(websocket)

    async def emitir_evento(self, evento: str, payload: dict[str, Any]) -> None:
        mensaje = {
            "evento": evento,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "payload": payload,
        }
        for conexion in list(self.conexiones):
            try:
                await conexion.send_json(mensaje)
            except (RuntimeError, OSError, WebSocketDisconnect):
                self.desconectar(conexion)


app = FastAPI(title="Sandy Hub Mock API", version="0.2.0")
estado_simulado = _cargar_datos_sinteticos()
gestor_ws = GestorWebSocket()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "modo": "simulado_nivel_1"}


@app.get("/residentes", response_model=list[Residente])
def listar_residentes() -> list[dict[str, Any]]:
    return estado_simulado["residentes"]


@app.get("/usuarios", response_model=list[Usuario])
def listar_usuarios() -> list[dict[str, Any]]:
    return estado_simulado["usuarios"]


@app.get("/agenda", response_model=list[EventoAgenda])
def listar_agenda() -> list[dict[str, Any]]:
    return estado_simulado["agenda"]


@app.get("/alertas", response_model=list[Alerta])
def listar_alertas() -> list[dict[str, Any]]:
    return estado_simulado["alertas"]


@app.post("/alertas", response_model=Alerta, status_code=201)
async def crear_alerta(datos: AlertaCrear) -> dict[str, Any]:
    nueva = Alerta(
        id=f"ale-{len(estado_simulado['alertas']) + 1:03d}",
        residente_id=datos.residente_id,
        tipo=datos.tipo,
        severidad=datos.severidad,
        estado="activa",
        mensaje=datos.mensaje,
        creada_en=datetime.now(timezone.utc).isoformat(),
    )
    registro = nueva.model_dump()
    estado_simulado["alertas"].append(registro)
    await gestor_ws.emitir_evento("alerta.creada", registro)
    return registro


@app.get("/signos-vitales", response_model=list[SignoVital])
def listar_signos_vitales() -> list[dict[str, Any]]:
    return estado_simulado["signos_vitales"]


@app.get("/tests", response_model=list[EvaluacionTest])
def listar_tests() -> list[dict[str, Any]]:
    return estado_simulado["tests"]


@app.get("/dispositivos", response_model=list[Dispositivo])
def listar_dispositivos() -> list[dict[str, Any]]:
    return estado_simulado["dispositivos"]


@app.get("/consentimientos", response_model=list[Consentimiento])
def listar_consentimientos() -> list[dict[str, Any]]:
    return estado_simulado["consentimientos"]


@app.websocket("/ws")
async def canal_eventos(websocket: WebSocket) -> None:
    await gestor_ws.conectar(websocket)
    try:
        while True:
            texto = await websocket.receive_text()
            await websocket.send_json(
                {
                    "evento": "cerebro.eco_recibido",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "payload": {"mensaje_recibido": texto},
                }
            )
    except WebSocketDisconnect:
        gestor_ws.desconectar(websocket)