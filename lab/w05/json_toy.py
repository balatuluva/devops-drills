"""json_toy.py - PY4E ch 13 style: JSON text -> Python lists and dicts -> JSON text."""
import json

data = '''
[
  {"name": "web-api", "port": 8080, "healthy": true},
  {"name": "auth-svc", "port": 9000, "healthy": false},
  {"name": "worker", "port": null, "healthy": true}
]'''

services = json.loads(data)          # str -> list of dicts
print("type:", type(services).__name__, "count:", len(services))
for svc in services:
    state = "OK" if svc["healthy"] else "DOWN"
    print(f'{svc["name"]:<9} port={svc["port"]} {state}')

down = [s["name"] for s in services if not s["healthy"]]
print("down:", down)

report = {"total": len(services), "down": down, "ports": [s["port"] for s in services if s["port"] is not None]}
print(json.dumps(report, indent=2))  # dict -> str (note: true/null spelling)

try:
    json.loads("{'name': 'single quotes are not JSON'}")
except json.JSONDecodeError as err:
    print("bad JSON:", err.msg)
