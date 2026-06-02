import json
from datetime import datetime, timezone
from pathlib import Path


class AuditLogger:
    def __init__(self, path: str = "logs/audit.log") -> None:
        self._path = Path(path)
        self._path.parent.mkdir(parents=True, exist_ok=True)

    def log(self, actor: str, action: str, detail: dict) -> None:
        record = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "actor": actor,
            "action": action,
            "detail": detail,
        }
        with self._path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
