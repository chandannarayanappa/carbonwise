from math import fsum
from validation import label, number, rows


def analyze(data):
    results = []
    for row in rows(data, "activities"):
        name = f"{label(row, 'activity')} ({label(row, 'unit')})"
        factor = number(row, "kg_per_unit")
        results.append((name, number(row, "baseline") * factor,
                        number(row, "alternative") * factor))
    results.append(("Total", fsum(x[1] for x in results), fsum(x[2] for x in results)))
    return [
        {"Activity": name, "Baseline kg CO₂e": round(baseline, 3),
         "Alternative kg CO₂e": round(alternative, 3),
         "Reduction kg CO₂e": round(baseline - alternative, 3)}
        for name, baseline, alternative in results
    ]
