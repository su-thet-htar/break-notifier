"""
Break notifier using plyer.

Examples:
  # fire once (quick check)
  python src/notifier.py --once

  # every 60 minutes with custom text
  python src/notifier.py --minutes 60 --title "Break" --message "Stand up & stretch"

  # test mode (no real notification; prints instead)
  python src/notifier.py --dry-run --once
"""
import argparse
import time
from plyer import notification


def notify_once(title: str, message: str, timeout: int = 10, dry_run: bool = False):
    if dry_run:
        print(f"[DRY RUN] {title}: {message} (timeout={timeout}s)")
        return
    notification.notify(title=title, message=message, timeout=timeout)


def main():
    p = argparse.ArgumentParser(description="Desktop break reminder")
    p.add_argument("--minutes", type=float, default=60, help="Interval in minutes")
    p.add_argument("--title", default="ALERT!!!", help="Notification title")
    p.add_argument(
        "--message",
        default="Take a break! It has been an hour!",
        help="Notification message",
    )
    p.add_argument("--timeout", type=int, default=10, help="Seconds on screen")
    p.add_argument("--once", action="store_true", help="Send one notification and exit")
    p.add_argument("--dry-run", action="store_true", help="Print instead of notifying")
    args = p.parse_args()

    # one-shot mode
    if args.once:
        notify_once(args.title, args.message, args.timeout, args.dry_run)
        return

    # loop mode
    interval = max(args.minutes, 0.1) * 60  # seconds (floor to avoid 0)
    try:
        while True:
            notify_once(args.title, args.message, args.timeout, args.dry_run)
            time.sleep(interval)
    except KeyboardInterrupt:
        # graceful exit with Ctrl+C
        print("\nExiting. Stay healthy! ✨")


if __name__ == "__main__":
    main()
