from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

import yaml

_DEFAULT_APP_DIR = Path.home() / ".wynnwillow"


@dataclass
class AppConfig:
    """
    Small configuration object for the WynnWillow hub.

    You do NOT have to touch this to use the hub.
    It simply decides:
    - Where to store small data files
    - What environment name is active
    """

    app_dir: Path
    env: str

    @classmethod
    def load(cls, overrides: Dict[str, Any] | None = None) -> "AppConfig":
        """
        Load config from (in order of priority):
        1. overrides dict
        2. config.yaml in the current folder (optional)
        3. simple defaults
        """
        overrides = overrides or {}
        env = overrides.get("env") or os.getenv("WYNN_ENV", "local")

        cfg_path = Path.cwd() / "config.yaml"
        file_cfg: Dict[str, Any] = {}
        if cfg_path.exists():
            with cfg_path.open() as f:
                file_cfg = yaml.safe_load(f) or {}

        def g(key: str, default: Any) -> Any:
            return overrides.get(key) or file_cfg.get(key) or default

        app_dir = Path(g("app_dir", _DEFAULT_APP_DIR))
        app_dir.mkdir(parents=True, exist_ok=True)

        return cls(
            app_dir=app_dir,
            env=env,
        )
