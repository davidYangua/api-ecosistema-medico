from fastapi.testclient import TestClient

from api.mock_app import app

cliente = TestClient(app)


def test_endpoints_de_los_ocho_recursos_responden_ok() -> None:
    rutas = [
        "/residentes",
        "/usuarios",
        "/agenda",
        "/alertas",
        "/signos-vitales",
        "/tests",
        "/dispositivos",
        "/consentimientos",
    ]
    for ruta in rutas:
        respuesta = cliente.get(ruta)
        assert respuesta.status_code == 200
        datos = respuesta.json()
        assert isinstance(datos, list)
        assert len(datos) >= 1


def test_crear_alerta_y_canal_websocket() -> None:
    with cliente.websocket_connect("/ws") as ws:
        respuesta = cliente.post(
            "/alertas",
            json={
                "residente_id": "res-001",
                "tipo": "sos",
                "severidad": "critica",
                "mensaje": "Prueba de alerta desde test",
            },
        )
        assert respuesta.status_code == 201
        evento_ws = ws.receive_json()
        assert evento_ws["evento"] == "alerta.creada"
        assert evento_ws["payload"]["residente_id"] == "res-001"