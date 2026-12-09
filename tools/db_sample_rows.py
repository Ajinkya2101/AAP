"""Markdown with the first 5 rows of every table in one or more PostgreSQL databases.

    python tools/db_sample_rows.py OUT.md TITLE INTRO.md DB[=LABEL] [DB[=LABEL] ...]

Connects to 127.0.0.1:5432 as postgres (password POSTGRES_PASSWORD, default "postgres"), read only.
Rows are ordered by the primary key (else the first column). Each table is printed transposed (one
row per column, one column per sample row) because many EBS tables are wide. Columns that are empty
in every sample row are listed under the table instead. INTRO.md is the text under the title;
"{stamp}" in it becomes the generation time.

docs/DATABASE-SAMPLE-ROWS.md was made from the synthetic databases (archived dumps restored into
scratch databases). Run it on the client replica (ebs_kk, aap_kk) only with OUT under client-data/,
which git ignores: those rows are client data.
"""

from __future__ import annotations

import datetime as dt
import decimal
import json
import os
import sys
import uuid

import psycopg

DSN = ("host=127.0.0.1 port=5432 user=postgres password=" + os.environ.get("POSTGRES_PASSWORD", "postgres")
       + " dbname={db}")
MAXLEN = 70
N = 5


def cell(v) -> str:  # noqa: ANN001
    if v is None:
        return ""
    if isinstance(v, (bytes, memoryview)):
        return f"<{len(bytes(v))} bytes>"
    if isinstance(v, (dict, list)):
        s = json.dumps(v, default=str, ensure_ascii=False)
    elif isinstance(v, dt.datetime):
        s = v.isoformat(sep=" ", timespec="seconds")
    elif isinstance(v, (dt.date, decimal.Decimal, uuid.UUID)):
        s = str(v)
    else:
        s = str(v)
    s = s.replace("\r", " ").replace("\n", " ").replace("|", "\\|")
    if len(s) > MAXLEN:
        s = s[: MAXLEN - 1] + "…"
    return s


def tables(conn) -> list[tuple[str, str, str | None]]:  # noqa: ANN001
    return conn.execute("""
        SELECT n.nspname, c.relname, obj_description(c.oid)
        FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
        WHERE c.relkind IN ('r', 'p') AND n.nspname NOT IN ('pg_catalog', 'information_schema')
          AND n.nspname NOT LIKE 'pg_toast%'
        ORDER BY n.nspname, c.relname""").fetchall()


def columns(conn, schema: str, table: str) -> list[tuple[str, str]]:  # noqa: ANN001
    return conn.execute("""
        SELECT a.attname, format_type(a.atttypid, a.atttypmod)
        FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
        WHERE n.nspname = %s AND c.relname = %s AND a.attnum > 0 AND NOT a.attisdropped
        ORDER BY a.attnum""", (schema, table)).fetchall()


def pk(conn, schema: str, table: str) -> list[str]:  # noqa: ANN001
    return [r[0] for r in conn.execute("""
        SELECT a.attname FROM pg_index i
        JOIN pg_class c ON c.oid = i.indrelid JOIN pg_namespace n ON n.oid = c.relnamespace
        JOIN pg_attribute a ON a.attrelid = c.oid AND a.attnum = ANY(i.indkey)
        WHERE i.indisprimary AND n.nspname = %s AND c.relname = %s
        ORDER BY array_position(i.indkey, a.attnum)""", (schema, table)).fetchall()]


def q(name: str) -> str:
    return '"' + name.replace('"', '""') + '"'


def render_db(db: str, label: str) -> tuple[list[str], list[tuple[str, int, int]]]:
    out: list[str] = []
    summary: list[tuple[str, int, int]] = []
    with psycopg.connect(DSN.format(db=db)) as conn:
        conn.execute("SET TRANSACTION READ ONLY")
        for schema, table, comment in tables(conn):
            full = f"{schema}.{table}"
            cols = columns(conn, schema, table)
            count = conn.execute(f"SELECT count(*) FROM {q(schema)}.{q(table)}").fetchone()[0]
            summary.append((full, count, len(cols)))
            out.append(f"#### `{full}`")
            out.append("")
            meta = f"{count:,} row(s) · {len(cols)} column(s)"
            if comment:
                meta += f" · {cell(comment)}"
            out.append(meta)
            out.append("")
            if count == 0:
                out.append("*Empty.* Columns: " + ", ".join(f"`{c}`" for c, _ in cols))
                out.append("")
                continue
            order = pk(conn, schema, table) or [cols[0][0]]
            # vector columns: print the dimension only
            select = ", ".join(
                f"CASE WHEN {q(c)} IS NULL THEN NULL ELSE '<vector ' || vector_dims({q(c)}) || '>' END AS {q(c)}"
                if t.startswith("vector") else q(c) for c, t in cols)
            try:
                rows = conn.execute(f"SELECT {select} FROM {q(schema)}.{q(table)} ORDER BY "
                                    + ", ".join(q(c) for c in order) + f" LIMIT {N}").fetchall()
            except psycopg.Error:
                conn.rollback()
                conn.execute("SET TRANSACTION READ ONLY")
                rows = conn.execute(f"SELECT {select} FROM {q(schema)}.{q(table)} LIMIT {N}").fetchall()
            shown, empty = [], []
            for i, (c, t) in enumerate(cols):
                vals = [cell(r[i]) for r in rows]
                (shown if any(vals) else empty).append((c, t, vals))
            out.append(f"Ordered by {', '.join(f'`{c}`' for c in order)}.")
            out.append("")
            out.append("| Column | Type | " + " | ".join(f"Row {i + 1}" for i in range(len(rows))) + " |")
            out.append("|---|---|" + "---|" * len(rows))
            for c, t, vals in shown:
                out.append(f"| `{c}` | {t} | " + " | ".join(vals) + " |")
            out.append("")
            if empty:
                out.append("Empty in these rows: " + ", ".join(f"`{c}`" for c, _, _ in empty))
                out.append("")
    return out, summary


def main() -> None:
    out_path, title, intro_file, *dbs = sys.argv[1:]
    with open(intro_file, encoding="utf-8") as f:
        intro = f.read().strip()
    body: list[str] = []
    index: list[str] = []
    for spec in dbs:
        db, _, label = spec.partition("=")
        label = label or db
        lines, summary = render_db(db, label)
        index.append(f"### {label}")
        index.append("")
        index.append("| Table | Rows | Columns |")
        index.append("|---|---:|---:|")
        for full, count, ncols in summary:
            index.append(f"| `{full}` | {count:,} | {ncols} |")
        index.append("")
        body.append(f"## {label}")
        body.append("")
        body.extend(lines)
    stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    text = "\n".join([f"# {title}", "", intro.replace("{stamp}", stamp), "", "## Tables and row counts", "",
                      *index, *body])
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text.rstrip() + "\n")
    print(f"wrote {out_path}: {len(text.splitlines())} lines")


if __name__ == "__main__":
    main()
