# TODO: helpers for saving screenshots, logs, etc.

def save_artifact(name: str, content: str):
    with open(f"artifacts/{name}", "w") as f:
        f.write(content)
    return f"artifacts/{name}"
