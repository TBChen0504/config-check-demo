from pathlib import Path

REQUIRED_KEYS = ("host", "port")


def check_file(path: str) -> list[str]:
    target = Path(path)
    if not target.exists():
        return ["missing_file"]

    content = target.read_text(encoding="utf-8")
    keys = {
        line.split("=", 1)[0].strip()
        for line in content.splitlines()
        if "=" in line and not line.strip().startswith("#")
    }
    return [f"missing:{k}" for k in REQUIRED_KEYS if k not in keys]


if __name__ == "__main__":
    print(check_file("app.cfg"))
