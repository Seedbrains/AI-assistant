import datetime, time, os
try:
    from zoneinfo import ZoneInfo
    z = ZoneInfo("Asia/Manila")
except Exception:
    z = None

now = datetime.datetime.now()
print("now (naive):", now)
print("now (tzaware):", now.astimezone().isoformat())
print("time.tzname:", time.tzname)
print("time.timezone (offset seconds):", time.timezone)
print("TZ env:", os.environ.get("TZ"))
if z:
    print("Asia/Manila (zoneinfo):", datetime.datetime.now(z))
