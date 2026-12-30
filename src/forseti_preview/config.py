"""Jurisdiction map (fictional court IDs in the preview)."""

JURISDICTIONS = {
    "demo-state": ["demo-supreme", "demo-appeals"],
    "demo-federal": ["demo-district", "demo-circuit"],
    "demo-all": ["demo-supreme", "demo-appeals", "demo-district", "demo-circuit"],
}


def resolve_jurisdiction(name: str) -> list[str]:
    key = name.strip().lower()
    if key not in JURISDICTIONS:
        opts = ", ".join(sorted(JURISDICTIONS))
        raise KeyError(f"Unknown jurisdiction '{name}'. Options: {opts}")
    return list(JURISDICTIONS[key])
