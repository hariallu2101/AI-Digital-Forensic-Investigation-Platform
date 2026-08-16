import csv
from collections import Counter

REQUIRED = {"timestamp", "src_ip", "dst_ip", "dst_port"}

def parse_network_csv(path):
    events = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = {h.strip() for h in (reader.fieldnames or [])}
        missing = REQUIRED - headers
        if missing:
            raise ValueError(f"CSV missing columns: {', '.join(sorted(missing))}")
        for row in reader:
            events.append({
                "timestamp": row.get("timestamp", ""),
                "src_ip": row.get("src_ip", ""),
                "dst_ip": row.get("dst_ip", ""),
                "dst_port": row.get("dst_port", ""),
                "bytes": row.get("bytes", "0")
            })

    ports = Counter(str(e["dst_port"]) for e in events)
    return {
        "event_count": len(events),
        "unique_destinations": len({e["dst_ip"] for e in events}),
        "top_ports": ports.most_common(10),
        "events": events
    }
