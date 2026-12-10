from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_monorepo_folders_exist() -> None:
    required_dirs = [
        "apps/tablet",
        "apps/panel",
        "services/hub",
        "packages/contratos",
        "packages/tokens",
    ]
    for rel_path in required_dirs:
        assert (ROOT / rel_path).is_dir(), f"Falta la carpeta requerida: {rel_path}"


def test_gitignore_excludes_secrets_and_data() -> None:
    gitignore = ROOT / ".gitignore"
    assert gitignore.is_file(), "Falta el archivo .gitignore en la raíz"
    content = gitignore.read_text(encoding="utf-8")
    for pattern in [".env", ".venv/", "node_modules/", "*.db", "datos/"]:
        assert pattern in content, f".gitignore debe excluir: {pattern}"


def test_ci_workflow_exists() -> None:
    ci_file = ROOT / ".github" / "workflows" / "ci.yml"
    assert ci_file.is_file(), "Falta .github/workflows/ci.yml"