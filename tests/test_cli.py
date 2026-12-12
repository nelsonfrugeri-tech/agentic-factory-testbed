from __future__ import annotations

from pathlib import Path

import pytest

from tarefas.cli import main


@pytest.fixture(autouse=True)
def file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    path = tmp_path / "tarefas.json"
    monkeypatch.setenv("TAREFAS_ARQUIVO", str(path))
    return path


def test_add_and_list(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["adicionar", "Comprar café"]) == 0
    assert main(["adicionar", "Ler o livro"]) == 0
    capsys.readouterr()
    assert main(["listar"]) == 0
    assert capsys.readouterr().out == "1. [ ] Comprar café\n2. [ ] Ler o livro\n"


def test_finish(capsys: pytest.CaptureFixture[str]) -> None:
    main(["adicionar", "Comprar café"])
    assert main(["concluir", "1"]) == 0
    assert capsys.readouterr().out.endswith("1. [x] Comprar café\n")


def test_finish_unknown_task(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["concluir", "9"]) == 1
    assert "não existe a tarefa 9" in capsys.readouterr().err


def test_empty_text_is_refused(capsys: pytest.CaptureFixture[str], file: Path) -> None:
    assert main(["adicionar", "  "]) == 1
    assert "não pode ser vazia" in capsys.readouterr().err
    assert not file.exists()
