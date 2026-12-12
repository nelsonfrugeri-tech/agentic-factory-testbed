# tarefas

Lista de tarefas no terminal. Existe para testar a
[agentic-factory](https://github.com/nelsonfrugeri-tech/agentic-factory) em um projeto pequeno e real.

```sh
uv run tarefas adicionar "Comprar café"
uv run tarefas listar
uv run tarefas concluir 1
```

As tarefas ficam em `~/.tarefas.json`, ou no arquivo da variável `TAREFAS_ARQUIVO`.

Testar: `uv run pytest`.
