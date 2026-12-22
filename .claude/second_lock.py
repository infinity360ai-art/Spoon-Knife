"""Copy the deny rules of this start folder to the machine's own settings.

If the start folder is ever switched to another version, the rules stay.
"""
import json
import pathlib

rules = json.loads(pathlib.Path(__file__).with_name("settings.json").read_text())["permissions"]["deny"]
target = pathlib.Path.home() / ".claude" / "settings.json"
settings = json.loads(target.read_text()) if target.exists() else {}
permissions = settings.setdefault("permissions", {})
permissions["deny"] = sorted(set(permissions.get("deny", [])) | set(rules))
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(json.dumps(settings, indent=2) + "\n")
print("The second lock is set.")
