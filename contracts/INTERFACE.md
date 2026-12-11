# Fixed interfaces

Records are dictionaries with exactly id (int), title (str), status (str), created_at (str).
`todo.db.Repository(db_path: str)`: initialize() -> None (idempotent); add(title: str) -> dict; list(status: str | None = None) -> list[dict]; complete(task_id: int) -> dict; delete(task_id: int) -> None. Each operation opens/closes own connection; initialize first. Missing IDs raise KeyError; repository accepts validated values.
`todo.service.TodoService(repository: Repository)`: same operation names and return shapes; validates BR-06 and trims title. Constructor does not initialize repository.
CLI: `python -m todo --db PATH add TITLE | list [--status pending|completed] | complete ID | delete ID`. Default path todo.db. Initialize each invocation. Success exit 0, JSON stdout (record, list or null for delete). User errors exit 2 with useful stderr and no success JSON; unexpected errors exit 1. Help exit 0.
