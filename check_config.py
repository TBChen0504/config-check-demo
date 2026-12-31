from pathlib import Path


def check_file(path: str) -> bool:
    return Path(path).exists()


if __name__ == "__main__":
    print(check_file("app.cfg"))
