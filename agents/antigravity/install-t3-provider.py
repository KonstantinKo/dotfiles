"""Seed the default Antigravity provider in an existing T3 Code home."""

from hashlib import sha256
import json
import os
from pathlib import Path
import tempfile


source = Path(__file__).resolve().parent
state_dir = Path.home() / ".t3/userdata"
settings_path = state_dir / "settings.json"
try:
    original = settings_path.read_bytes()
except FileNotFoundError:
    raise SystemExit(0)

settings = json.loads(original)
providers = settings.setdefault("providerInstances", {})
instance_id = "antigravity"
if instance_id in providers and providers[instance_id].get("driver") != "antigravity":
    raise SystemExit(0)
if instance_id not in providers and any(
    provider.get("driver") == "antigravity" for provider in providers.values()
):
    raise SystemExit(0)

# T3 keeps this provider's preferences in a directory keyed by its instance ID.
profile_dir = state_dir / "providers/antigravity" / sha256(instance_id.encode()).hexdigest()
profile_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
config_dir = profile_dir / "config"
config_dir.mkdir(exist_ok=True)
config_path = config_dir / "config.json"
defaults = (source / "config.json").read_bytes()
try:
    fd = os.open(config_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
except FileExistsError:
    pass
else:
    with os.fdopen(fd, "wb") as target:
        target.write(defaults)
    print(f"seeded Antigravity settings at {config_path}")

if instance_id not in providers:
    # T3 caches settings and can overwrite an external edit during a save.
    backend_running = True
    try:
        runtime = json.loads((state_dir / "server-runtime.json").read_text())
        os.kill(runtime["pid"], 0)
    except (FileNotFoundError, ProcessLookupError):
        backend_running = False
    except PermissionError:
        pass
    if backend_running:
        print("T3 Code is running. Add Antigravity in Settings → Providers.")
        raise SystemExit(0)

    providers[instance_id] = json.loads((source / "t3-provider.json").read_text())
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=state_dir, delete=False
    ) as pending:
        replacement = Path(pending.name)
        try:
            json.dump(settings, pending, indent=2, ensure_ascii=False)
            pending.write("\n")
            pending.close()
            if settings_path.read_bytes() != original:
                raise SystemExit("T3 Code settings changed during install. Rerun ./install.sh.")
            os.replace(replacement, settings_path)
            print(f"added Antigravity provider to {settings_path}")
        finally:
            replacement.unlink(missing_ok=True)
