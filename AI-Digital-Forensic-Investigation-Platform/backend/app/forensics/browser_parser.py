import sqlite3
from datetime import datetime, timedelta, timezone

# Chromium timestamps are microseconds since 1601-01-01 UTC.
def chromium_time(value):
    if not value:
        return ""
    try:
        epoch = datetime(1601, 1, 1, tzinfo=timezone.utc)
        return (epoch + timedelta(microseconds=int(value))).isoformat()
    except Exception:
        return str(value)

def parse_browser_history(path):
    result = {"visits": [], "downloads": []}
    conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        cur = conn.cursor()
        try:
            rows = cur.execute("""
                SELECT urls.url, urls.title, urls.visit_count,
                       visits.visit_time
                FROM visits
                JOIN urls ON urls.id = visits.url
                ORDER BY visits.visit_time DESC
                LIMIT 500
            """).fetchall()
            result["visits"] = [
                {
                    "url": r[0],
                    "title": r[1] or "",
                    "visit_count": r[2] or 0,
                    "last_visit": chromium_time(r[3])
                } for r in rows
            ]
        except sqlite3.Error:
            pass

        try:
            rows = cur.execute("""
                SELECT target_path, tab_url, start_time
                FROM downloads
                ORDER BY start_time DESC
                LIMIT 200
            """).fetchall()
            result["downloads"] = [
                {"target_path": r[0], "url": r[1], "start_time": chromium_time(r[2])}
                for r in rows
            ]
        except sqlite3.Error:
            pass
    finally:
        conn.close()

    return result
