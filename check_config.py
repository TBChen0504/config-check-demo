from pathlib import Path

REQUIRED_KEYS = ("host", "port")

def check_file(path: str) -> list[str]:
    target = Path(path)
    if not target.exists():
        return ["missing_file"]

    config: dict[str, str] = {}
    for line in target.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if "=" in stripped and not stripped.startswith("#"):
            key, val = stripped.split("=", 1)
            config[key.strip()] = val.strip()

    errors = [f"missing:{k}" for k in REQUIRED_KEYS if k not in config]
    if "port" in config and not config["port"].isdigit():
        errors.append("invalid:port")
    return errors

if __name__ == "__main__":
    print(check_file("app.cfg"))
