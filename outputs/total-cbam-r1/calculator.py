"""Limited synthetic CBAM exposure estimator; not a filing tool."""
import csv
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent

def decimal(value, name, low=Decimal(0), high=None):
    try:
        d = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise ValueError(f"Invalid {name}") from exc
    if not d.is_finite() or d < low or (high is not None and d > high):
        raise ValueError(f"Out of range: {name}")
    return d

def benchmark(cn, route, year, column):
    if year != 2026 or column not in ("a", "b"):
        raise ValueError("Unsupported year or column; check operative legal table")
    with (HERE / "benchmark_2026_sample.csv").open(encoding="utf-8", newline="") as f:
        matches = [r for r in csv.DictReader(f) if (r["cn"], r["route_indicator"], r["import_year"]) == (cn, route, str(year))]
    if len(matches) != 1:
        raise ValueError("No unique benchmark; no fallback")
    return decimal(matches[0][f"bm_{column}_tco2e_per_t"], "benchmark")

def calculate(s):
    if s.get("mode") != "SYNTHETIC_TRAINING" or s.get("import_year") != 2026:
        raise ValueError("Training scenarios, 2026 only")
    mass = decimal(s["mass_t"], "mass")
    if mass == 0:
        raise ValueError("Mass must be positive")
    see = decimal(s["see_tco2e_per_t"], "SEE")
    price = decimal(s["price_eur_per_certificate"], "hypothetical price")
    method = s["method"]
    if method == "ACTUAL_SIMPLE":
        f = decimal(s["cbam_factor"], "factor", high=Decimal(1))
        if f != Decimal("0.975"):
            raise ValueError("2026 factor must be 0.975 in this example")
        cscf = decimal(s["cscf"], "CSCF", high=Decimal(1))
        bm = benchmark(s["cn"], s["route"], s["import_year"], "a")
        sefa = bm * f * cscf
    elif method == "SUPPLIED_SEFA":
        if not s.get("sefa_evidence"):
            raise ValueError("Complex good needs explicit SEFA evidence / scenario explanation")
        sefa = decimal(s["sefa_tco2e_per_t"], "SEFA")
    else:
        raise ValueError("Unsupported method; default route calculation is not implemented")
    embedded = mass * see
    faa = mass * sefa
    # Scenario-level nonnegative exposure only; not official declaration rounding.
    exposure = max(Decimal(0), embedded - faa)
    return {k: str(v) for k,v in {
        "embedded_tco2e": embedded, "sefa_tco2e_per_t": sefa,
        "faa_tco2e": faa, "illustrative_certificates_before_carbon_price_credit": exposure,
        "illustrative_cost_eur": exposure * price}.items()}

if __name__ == "__main__":
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            print(json.dumps(calculate(json.load(f)), indent=2))
    except (KeyError, ValueError, OSError, IndexError) as exc:
        sys.exit(str(exc))
