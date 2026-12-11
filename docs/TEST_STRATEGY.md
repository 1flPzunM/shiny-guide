# Testing

Run `python -m unittest discover -s tests -v` and `python scripts/check_state.py`. Actions runs both on push and pull request. Use isolated temporary databases. Test positive, negative, boundary, persistence, idempotency, SQL-like literals, CLI exit codes and regression. Add tests each task; never weaken previous tests. Record actual observed evidence for exact candidate SHA; unexecuted tests are pending. CI success is not proof of complete correctness. No coverage threshold in this experiment.
