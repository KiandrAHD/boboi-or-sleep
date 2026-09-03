"""
Utility functions and helpers for the boboi-or-sleep application.

Provides time formatting, input parsing, terminal controls,
Windows UTF-8 console initialization, and developer wellness messages.
"""

import os
import random
import re
import sys
from typing import List, Optional


DEVELOPER_SLEEP_TIPS: List[str] = [
    "Resting boosts algorithmic problem solving by 40%.",
    "Eyes need a break from blue light. Close your eyes and breathe.",
    "Bugs are easier to solve with a well-rested mind.",
    "Even top-tier senior engineers need 7-8 hours of quality sleep.",
    "Commit your code, push to remote, and sleep like a daemon in peace.",
    "Hydrate yourself and let the background threads recharge.",
    "Pro Tip: Don't debug at 3 AM. It will be 1 line of fix tomorrow morning.",
]


def init_terminal_environment() -> None:
    """
    Initialize terminal environment for proper UTF-8 and ANSI escape code support,
    especially on Windows systems.
    """
    if sys.platform == "win32":
        try:
            if hasattr(sys.stdout, "reconfigure"):
                sys.stdout.reconfigure(encoding="utf-8", errors="replace")
            if hasattr(sys.stderr, "reconfigure"):
                sys.stderr.reconfigure(encoding="utf-8", errors="replace")
            # Enable ANSI escape code processing on Windows cmd / PowerShell
            os.system("")
        except Exception:
            pass


def format_duration(seconds: int) -> str:
    """
    Format a duration in seconds into a human-readable HH:MM:SS string.

    Args:
        seconds (int): Total seconds to format.

    Returns:
        str: Formatted time string (e.g. '00:25:00' or '01:30:15').

    Examples:
        >>> format_duration(90)
        '00:01:30'
        >>> format_duration(3665)
        '01:01:05'
    """
    if seconds < 0:
        seconds = 0
    hrs: int = seconds // 3600
    mins: int = (seconds % 3600) // 60
    secs: int = seconds % 60
    return f"{hrs:02d}:{mins:02d}:{secs:02d}"


def parse_time_input(time_input: str) -> Optional[int]:
    """
    Parse a user time string into total seconds.

    Supports inputs like '25m', '1h', '45s', '30', or '1h30m'.

    Args:
        time_input (str): User provided string representation of duration.

    Returns:
        Optional[int]: Total duration in seconds, or None if invalid.

    Examples:
        >>> parse_time_input("25m")
        1500
        >>> parse_time_input("1h")
        3600
        >>> parse_time_input("45s")
        45
    """
    cleaned: str = time_input.strip().lower()
    if not cleaned:
        return None

    if cleaned.isdigit():
        return int(cleaned)

    pattern = r'(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?'
    match = re.fullmatch(pattern, cleaned)
    if not match or not any(match.groups()):
        return None

    hours: int = int(match.group(1)) if match.group(1) else 0
    minutes: int = int(match.group(2)) if match.group(2) else 0
    seconds: int = int(match.group(3)) if match.group(3) else 0

    total: int = hours * 3600 + minutes * 60 + seconds
    return total if total > 0 else None


def clear_screen() -> None:
    """Clear the terminal screen cross-platform."""
    os.system("cls" if os.name == "nt" else "clear")


def get_random_sleep_tip() -> str:
    """
    Retrieve a randomized developer wellness and sleep tip.

    Returns:
        str: Motivational wellness quote.
    """
    return random.choice(DEVELOPER_SLEEP_TIPS)


def safe_exit(code: int = 0) -> None:
    """
    Safely exit the terminal application.

    Args:
        code (int, optional): Exit status code. Defaults to 0.
    """
    sys.exit(code)

