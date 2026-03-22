import ast
import math
from collections.abc import Mapping


def _sum(*args):
    return float(sum(args))


def _avg(*args):
    return float(sum(args) / len(args)) if args else 0.0


def _count(*args):
    return float(len([a for a in args if a not in (None, "", [], False)]))


def _count_if(*args):
    return float(sum(1 for a in args if bool(a)))


ALLOWED_FUNCS = {
    "sum": _sum,
    "avg": _avg,
    "min": lambda *args: float(min(args)) if args else 0.0,
    "max": lambda *args: float(max(args)) if args else 0.0,
    "count": _count,
    "count_if": _count_if,
    "abs": lambda x: float(abs(x)),
    "round": lambda x, n=0: float(round(x, int(n))),
    "if_": lambda cond, a, b: a if cond else b,
    "exists": lambda x: float(x not in (None, "", [], False)),
    "sqrt": lambda x: float(math.sqrt(x)),
}

ALLOWED_BINOPS = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: lambda a, b: a / b,
    ast.Pow: lambda a, b: a**b,
    ast.Mod: lambda a, b: a % b,
}

ALLOWED_CMPOPS = {
    ast.Eq: lambda a, b: a == b,
    ast.NotEq: lambda a, b: a != b,
    ast.Gt: lambda a, b: a > b,
    ast.GtE: lambda a, b: a >= b,
    ast.Lt: lambda a, b: a < b,
    ast.LtE: lambda a, b: a <= b,
}


class ScoringService:
    def normalize_formula(self, formula: str) -> str:
        return formula.replace("if(", "if_(")

    def eval_formula(self, formula: str, values: Mapping[str, float | str | bool]) -> float:
        tree = ast.parse(self.normalize_formula(formula), mode="eval")
        result = self._eval(tree.body, values)
        if isinstance(result, bool):
            return 1.0 if result else 0.0
        return float(result)

    def eval_condition(self, formula: str, values: Mapping[str, float | str | bool]) -> bool:
        tree = ast.parse(self.normalize_formula(formula), mode="eval")
        return bool(self._eval(tree.body, values))

    def _eval(self, node, values):
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            return values.get(node.id, 0)
        if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_BINOPS:
            return ALLOWED_BINOPS[type(node.op)](self._eval(node.left, values), self._eval(node.right, values))
        if isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.USub):
                return -self._eval(node.operand, values)
            if isinstance(node.op, ast.Not):
                return not bool(self._eval(node.operand, values))
        if isinstance(node, ast.BoolOp):
            vals = [bool(self._eval(v, values)) for v in node.values]
            return all(vals) if isinstance(node.op, ast.And) else any(vals)
        if isinstance(node, ast.Compare):
            left = self._eval(node.left, values)
            for op_node, comparator in zip(node.ops, node.comparators):
                right = self._eval(comparator, values)
                if not ALLOWED_CMPOPS[type(op_node)](left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ALLOWED_FUNCS:
            args = [self._eval(arg, values) for arg in node.args]
            return ALLOWED_FUNCS[node.func.id](*args)
        raise ValueError(f"Unsupported formula node: {type(node).__name__}")
