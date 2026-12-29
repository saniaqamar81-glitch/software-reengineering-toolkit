"""
Refactor Analyzer - AST-based Python complexity analysis.

Part of the Software Re-Engineering Toolkit. Parses Python source with
the standard-library `ast` module and reports per-function metrics that
help identify refactoring candidates in legacy code:

- length in lines
- cyclomatic complexity estimate (1 + branching nodes)
- maximum nesting depth

Usage:
    python refactor_analyzer.py            # analyze built-in sample
    python refactor_analyzer.py legacy.py  # analyze a file

Author: Sania Qamar (UMT Lahore). No external dependencies.
"""

import ast
import sys
from dataclasses import dataclass

BRANCH_NODES = (ast.If, ast.For, ast.While, ast.And, ast.Or,
                ast.ExceptHandler, ast.comprehension, ast.IfExp)
NESTING_NODES = (ast.If, ast.For, ast.While, ast.With, ast.Try)


@dataclass
class FunctionReport:
    name: str
    lineno: int
    length: int
    complexity: int
    max_nesting: int

    @property
    def needs_refactoring(self) -> bool:
        return self.length > 30 or self.complexity > 10 or self.max_nesting > 3


def max_nesting(node: ast.AST, depth: int = 0) -> int:
    """Deepest nesting of control-flow blocks under `node`."""
    best = depth
    for child in ast.iter_child_nodes(node):
        child_depth = depth + 1 if isinstance(child, NESTING_NODES) else depth
        best = max(best, max_nesting(child, child_depth))
    return best


def analyze(source: str) -> list[FunctionReport]:
    tree = ast.parse(source)
    reports = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            complexity = 1 + sum(
                isinstance(n, BRANCH_NODES) for n in ast.walk(node))
            reports.append(FunctionReport(
                name=node.name,
                lineno=node.lineno,
                length=(node.end_lineno or node.lineno) - node.lineno + 1,
                complexity=complexity,
                max_nesting=max_nesting(node),
            ))
    return reports


SAMPLE = '''
def process_orders(orders, discount):
    total = 0
    for order in orders:
        if order["paid"]:
            for item in order["items"]:
                if item["price"] > 100 and discount:
                    total += item["price"] * 0.9
                else:
                    total += item["price"]
    return total

def greet(name):
    return f"Hello, {name}!"
'''


def main() -> None:
    source = open(sys.argv[1]).read() if len(sys.argv) > 1 else SAMPLE
    print(f"{'function':<20} {'line':>5} {'len':>5} {'complexity':>11} {'nesting':>8}  flag")
    for r in analyze(source):
        flag = "REFACTOR?" if r.needs_refactoring else "ok"
        print(f"{r.name:<20} {r.lineno:>5} {r.length:>5} "
              f"{r.complexity:>11} {r.max_nesting:>8}  {flag}")


if __name__ == "__main__":
    main()
