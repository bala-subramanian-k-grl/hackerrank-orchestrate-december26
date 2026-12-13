"""Exact arithmetic for the agent. Every result carries the formula that produced it."""
from __future__ import annotations

import ast
import datetime as dt
import math
import operator
from decimal import ROUND_FLOOR, ROUND_HALF_EVEN, Decimal, getcontext

getcontext().prec = 34


def D(x) -> Decimal:
    if isinstance(x, list):
        return sum((D(v) for v in x), Decimal(0))
    return Decimal(str(x))


def out(x: Decimal | None, places: int | None = 2):
    if x is None:
        return None
    if places is not None:
        x = x.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_EVEN)
    return int(x) if x == x.to_integral_value() else float(x)


def _cost_per_outcome(spend, outcomes, **_):
    s, o = D(spend), D(outcomes)
    if o == 0:
        return {"result": None, "status": "unavailable", "formula": f"{s} / 0 outcomes"}
    return {"result": out(s / o), "spend": out(s), "outcomes": out(o, None), "formula": f"{s} / {o}"}


def _rate_pct(numerator, denominator, **_):
    n, d = D(numerator), D(denominator)
    if d == 0:
        return {"result": None, "status": "unavailable", "formula": f"{n} / 0"}
    return {"result": out(n * 100 / d), "formula": f"{n} / {d} x 100"}


def _net_value(outcomes, value_per_outcome, spend, incentive_per_outcome=0, **_):
    o, v, s, i = D(outcomes), D(value_per_outcome), D(spend), D(incentive_per_outcome)
    return {"result": out(o * (v - i) - s), "formula": f"{o} x ({v} - {i}) - {s}"}


def _project_outcomes(price, hist_outcomes, hist_spend, rounding="floor", **_):
    p, ho, hs = D(price), D(hist_outcomes), D(hist_spend)
    raw = p * ho / hs
    if rounding == "floor":
        res = raw.to_integral_value(rounding=ROUND_FLOOR)
    elif rounding == "round":
        res = raw.to_integral_value(rounding=ROUND_HALF_EVEN)
    else:
        res = raw
    return {"result": out(res, None if rounding in ("floor", "round") else 4), "unrounded": out(raw, 4),
            "formula": f"{p} x {ho} / {hs} ({rounding})"}


def _test_cost(arms, price_per_arm, one_time_fees=0, **_):
    a, p, f = D(arms), D(price_per_arm), D(one_time_fees)
    return {"result": out(a * p + f), "formula": f"{a} x {p} + {f}"}


def _add_days(date, days, **_):
    d = dt.date.fromisoformat(date) + dt.timedelta(days=int(days))
    return {"result": d.isoformat(), "formula": f"{date} + {int(days)} days"}


def _result_date(start_date, delivery_days, review_days, **_):
    total = int(delivery_days) + int(review_days)
    d = dt.date.fromisoformat(start_date) + dt.timedelta(days=total)
    return {"result": d.isoformat(), "formula": f"{start_date} (day zero) + {int(delivery_days)} delivery + {int(review_days)} review days"}


_BIN = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow}
_FUN = {"floor": lambda x: x.to_integral_value(rounding=ROUND_FLOOR),
        "ceil": lambda x: Decimal(math.ceil(x)),
        "round": lambda x, n=0: x.quantize(Decimal(1).scaleb(-int(n)), rounding=ROUND_HALF_EVEN),
        "min": min, "max": max, "abs": abs, "sum": lambda *a: sum(a, Decimal(0))}


def _eval(node):
    if isinstance(node, ast.Expression):
        return _eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return Decimal(str(node.value))
    if isinstance(node, ast.BinOp) and type(node.op) in _BIN:
        return _BIN[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = _eval(node.operand)
        return -v if isinstance(node.op, ast.USub) else v
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUN and not node.keywords:
        return _FUN[node.func.id](*[_eval(a) for a in node.args])
    raise ValueError(f"unsupported expression element: {ast.dump(node)[:60]}")


def _expr(expression, places=4, **_):
    v = _eval(ast.parse(str(expression), mode="eval"))
    return {"result": out(Decimal(v), int(places)), "formula": str(expression)}


OPS = {"cost_per_outcome": _cost_per_outcome, "rate_pct": _rate_pct, "net_value": _net_value,
       "project_outcomes": _project_outcomes, "test_cost": _test_cost, "add_days": _add_days,
       "result_date": _result_date, "expr": _expr}


def calculate(cv=None, op: str = "", args: dict | None = None, **_) -> dict:
    if op not in OPS:
        raise ValueError(f"unknown op {op!r}; use one of {sorted(OPS)}")
    return {"op": op, **OPS[op](**(args or {}))}
