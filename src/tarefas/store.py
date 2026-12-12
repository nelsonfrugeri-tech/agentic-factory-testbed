"""Guarda as tarefas em um arquivo JSON."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Task:
    number: int
    text: str
    done: bool = False


class Store:
    def __init__(self, path: Path) -> None:
        self.path = path

    def all(self) -> list[Task]:
        if not self.path.exists():
            return []
        return [Task(**item) for item in json.loads(self.path.read_text("utf-8"))]

    def add(self, text: str) -> Task:
        text = text.strip()
        if not text:
            raise ValueError("a tarefa não pode ser vazia")
        tasks = self.all()
        task = Task(max((item.number for item in tasks), default=0) + 1, text)
        self._save([*tasks, task])
        return task

    def finish(self, number: int) -> Task:
        tasks = self.all()
        for task in tasks:
            if task.number == number:
                task.done = True
                self._save(tasks)
                return task
        raise ValueError(f"não existe a tarefa {number}")

    def _save(self, tasks: list[Task]) -> None:
        self.path.write_text(json.dumps([asdict(task) for task in tasks], ensure_ascii=False, indent=2), "utf-8")
