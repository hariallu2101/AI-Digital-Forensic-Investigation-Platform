from pathlib import Path
from datetime import datetime, timezone

def basic_metadata(path: Path):
    stat = path.stat()
    return {
        "filename": path.name,
        "extension": path.suffix.lower(),
        "size": stat.st_size,
        "modified": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(),
        "created": datetime.fromtimestamp(stat.st_ctime, timezone.utc).isoformat()
    }
