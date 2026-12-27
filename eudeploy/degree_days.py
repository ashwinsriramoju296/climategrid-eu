"""Degree-day and cooling-energy helpers for climategrid-eu (Apache-2.0 upstream: pydata/xarray)."""


def degree_days(temps, base=18.0):
    """Return (heating_degree_days, cooling_degree_days) for daily mean temperatures."""
    values = [float(t) for t in temps]
    if not values:
        raise ValueError("temperatures must not be empty")
    hdd = 0.0
    cdd = 0.0
    for t in values:
        if t > base:
            cdd += t - base
        elif t < base:
            hdd += base - t
    return round(hdd, 3), round(cdd, 3)


def cooling_energy_kwh(cdd, area_m2, w_per_m2_k, hours_per_day=24.0):
    """Estimate cooling energy in kWh from cooling degree days."""
    if area_m2 < 0 or w_per_m2_k < 0 or cdd < 0:
        raise ValueError("inputs must not be negative")
    return round(cdd * hours_per_day * area_m2 * w_per_m2_k / 1000.0, 3)


def monthly_totals(temps_by_month, base=18.0):
    """Return {month: (hdd, cdd)} for a mapping of month to daily temperatures."""
    return {month: degree_days(temps, base) for month, temps in temps_by_month.items()}


def site_report(temps, base=18.0, area_m2=100.0, w_per_m2_k=30.0):
    """Return a compact cooling/heating report for one site."""
    values = [float(t) for t in temps]
    hdd, cdd = degree_days(values, base)
    return {
        "days": len(values),
        "base_c": base,
        "hdd": hdd,
        "cdd": cdd,
        "cooling_kwh": cooling_energy_kwh(cdd, area_m2, w_per_m2_k),
    }
