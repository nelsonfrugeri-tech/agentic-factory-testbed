"""Comandos do programa."""

from __future__ import annotations

import argparse
import os
import sys
from collections.abc import Sequence
from pathlib import Path

from tarefas.store import Store, Task


def show(task: Task) -> str:
    return f"{task.number}. [{'x' if task.done else ' '}] {task.text}"


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tarefas", description="Lista de tarefas no terminal.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("adicionar", help="cria uma tarefa").add_argument("texto")
    commands.add_parser("listar", help="mostra as tarefas")
    commands.add_parser("concluir", help="marca uma tarefa como feita").add_argument("numero", type=int)
    options = parser.parse_args(argv)

    store = Store(Path(os.environ.get("TAREFAS_ARQUIVO") or Path.home() / ".tarefas.json"))
    try:
        if options.command == "adicionar":
            print(show(store.add(options.texto)))
        elif options.command == "concluir":
            print(show(store.finish(options.numero)))
        else:
            for task in store.all():
                print(show(task))
    except ValueError as error:
        print(f"tarefas: {error}", file=sys.stderr)
        return 1
    return 0
