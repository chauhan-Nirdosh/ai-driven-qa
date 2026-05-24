import os
import yaml


def load_config(path: str = None) -> dict:
    base = os.path.dirname(__file__)
    cfg_path = path or os.path.join(base, "config.yaml")
    with open(cfg_path, "r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    return data


CONFIG = load_config()
