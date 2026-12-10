import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_b2_files_and_fixtures_exist() -> None:
    required_files = [
        "packages/contratos/package.json",
        "packages/contratos/tsconfig.json",
        "packages/contratos/src/index.ts",
        "packages/contratos/fixtures/datos_prueba.json",
        "services/hub/api/__init__.py",
        "services/hub/api/schemas.py",
        "services/hub/api/mock_app.py",
        "services/hub/Dockerfile",
        "docker-compose.yml",
    ]
    for rel_path in required_files:
        assert (ROOT / rel_path).is_file(), f"Falta archivo requerido para B2: {rel_path}"


def test_fixtures_contain_all_eight_synthetic_resources() -> None:
    fixtures_file = ROOT / "packages/contratos/fixtures/datos_prueba.json"
    data = json.loads(fixtures_file.read_text(encoding="utf-8"))
    expected_resources = [
        "residentes",
        "usuarios",
        "agenda",
        "alertas",
        "signos_vitales",
        "tests",
        "dispositivos",
        "consentimientos",
    ]
    for resource in expected_resources:
        assert resource in data, f"Falta el recurso sintético en fixtures: {resource}"
        assert len(data[resource]) >= 1, f"El recurso {resource} debe tener al menos 1 registro ficticio"


def test_typescript_contracts_cover_resources_and_ws_events() -> None:
    contracts_ts = (ROOT / "packages/contratos/src/index.ts").read_text(encoding="utf-8")
    expected_types = [
        "Residente",
        "Usuario",
        "EventoAgenda",
        "Alerta",
        "SignoVital",
        "EvaluacionTest",
        "Dispositivo",
        "Consentimiento",
        "EventoWebSocketHub",
    ]
    for type_name in expected_types:
        assert type_name in contracts_ts, f"Falta el tipo en packages/contratos: {type_name}"