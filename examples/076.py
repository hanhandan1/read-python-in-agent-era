from datetime import datetime, timedelta, timezone
start = datetime(2026, 1, 1, 18, 0, tzinfo=timezone.utc)
zone = timezone(timedelta(hours=8))
local = start.astimezone(zone)
print(local.isoformat())
print(local == start)
