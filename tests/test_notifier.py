import subprocess, sys

def test_cli_dry_run_once():
    # Runs instantly; doesn't open a real OS notification
    out = subprocess.check_output([sys.executable, "src/notifier.py", "--dry-run", "--once"])
    assert b"[DRY RUN]" in out
