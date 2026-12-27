# Querypipe

**A single-binary CLI tool to stream JSON/CSV logs from stdin directly into local DuckDB and query them via SQL without writing boilerplate scripts.**

Writing ad‑hoc scripts to ingest logs into a database is a repetitive chore. You end up copy‑pasting the same parsing boilerplate for every new log format, constantly updating scripts whenever the schema changes, and wasting hours debugging why a query returns nothing.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

<!-- Honest and short: what it does NOT do, known gaps. -->

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
