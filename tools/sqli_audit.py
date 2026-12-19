#!/usr/bin/env python3
"""Scanner AST simples para detectar concatenação/formatação em consultas SQL."""
import ast
import sys
from pathlib import Path

SQL_WORDS = ("select ", "insert ", "update ", "delete ")
DANGEROUS_CALLS = {"execute", "executemany", "execute_query"}

class Visitor(ast.NodeVisitor):
    def __init__(self, path: Path):
        self.path = path
        self.findings = []

    def visit_Call(self, node: ast.Call):
        name = ""
        if isinstance(node.func, ast.Attribute):
            name = node.func.attr
        elif isinstance(node.func, ast.Name):
            name = node.func.id
        if name in DANGEROUS_CALLS and node.args:
            arg = node.args[0]
            risky = isinstance(arg, (ast.JoinedStr, ast.BinOp)) or (
                isinstance(arg, ast.Call)
                and isinstance(arg.func, ast.Attribute)
                and arg.func.attr == "format"
            )
            src = ""
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                src = arg.value.lower()
            if risky or any(w in src for w in SQL_WORDS):
                self.findings.append((node.lineno, name))
        self.generic_visit(node)

def scan(path: Path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    v = Visitor(path)
    v.visit(tree)
    return v.findings

def severity(impact=3, likelihood=3):
    score = impact * likelihood
    if score >= 9: return score, "Crítica"
    if score == 6: return score, "Alta"
    if score >= 3: return score, "Média"
    return score, "Baixa"

def main(targets):
    rows = []
    for t in targets:
        p = Path(t)
        if not p.exists() or p.suffix != ".py":
            continue
        for line, call in scan(p):
            score, label = severity()
            rows.append((p.name, line, call, score, label))
    print("| Arquivo | Linha | Chamada | Score | Severidade |")
    print("|---|---|---|---|---|")
    for r in rows:
        print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |")
    if not rows:
        print("\nNenhum padrão suspeito encontrado.")
        return 0
    print(f"\nTotal de achados: {len(rows)}")
    return 1 if rows else 0

if __name__ == "__main__":
    targets = sys.argv[1:] or ["app.py", "app_vulneravel.py"]
    sys.exit(main(targets))