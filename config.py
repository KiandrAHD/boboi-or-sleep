"""
Configuration module for the boboi-or-sleep application.

Contains application constants, color themes, ASCII art frames,
and animation timing configurations.
"""

from typing import Final, List, Tuple
from dataclasses import dataclass


@dataclass(frozen=True)
class ThemeColors:
    """Color palette using modern Catppuccin & Cyberpunk terminal tones."""
    PRIMARY: str = "#89b4fa"      # Blue / Cyber Blue
    SECONDARY: str = "#cba6f7"    # Mauve / Purple
    ACCENT: str = "#f9e2af"       # Yellow / Gold (Zzz sleep sparkles)
    SUCCESS: str = "#a6e3a1"      # Green / Terminal status active
    WARNING: str = "#fab387"      # Peach / Alert
    DANGER: str = "#f38ba8"       # Red / Termination
    MUTED: str = "#6c7086"        # Overlay grey
    TEXT: str = "#cdd6f4"         # Main bright text
    SUBTEXT: str = "#a6adc8"      # Subtitle text
    BG_PANEL: str = "#181825"     # Dark slate base
    BORDER: str = "#585b70"       # Subtle border


# Metadata Constants
APP_NAME: Final[str] = "BoBoi-or-Sleep"
APP_VERSION: Final[str] = "2.0.0"
APP_TAGLINE: Final[str] = "Balancing Terminal Hacker Productivity & Quality Rest"

# Animation Constants
DEFAULT_FPS: Final[int] = 12
DEFAULT_SLEEP_DURATION_SEC: Final[int] = 1800  # 30 Minutes default rest
ZZZ_CYCLE_FRAMES: Final[int] = 8

# ASCII Sleeping Character Frames (Face variations while resting)
SLEEP_AVATAR_FRAMES: Final[List[List[str]]] = [
    [
        r"      .-------------------.      ",
        r"     /   ______________   \     ",
        r"    |   |  -        -  |   |    ",
        r"    |   |  ( -    - )  |   |    ",
        r"    |   |       3      |   |    ",
        r"     \   \____________/   /     ",
        r"      '-------------------'      ",
        r"        [ orangnya bobo ]        ",
    ],
    [
        r"      .-------------------.      ",
        r"     /   ______________   \     ",
        r"    |   |  u        u  |   |    ",
        r"    |   |  ( u    u )  |   |    ",
        r"    |   |       .      |   |    ",
        r"     \   \____________/   /     ",
        r"      '-------------------'      ",
        r"        [ orangnya bobo ]        ",
    ],
    [
        r"      .-------------------.      ",
        r"     /   ______________   \     ",
        r"    |   |  _        _  |   |    ",
        r"    |   |  ( _    _ )  |   |    ",
        r"    |   |       o      |   |    ",
        r"     \   \____________/   /     ",
        r"      '-------------------'      ",
        r"        [ mimpi indah.. ]        ",
    ],
]

# Floating Zzz ASCII Progression
# Each tuple has: (display_text, col_offset, row_offset)
ZZZ_OFFSETS: Final[List[Tuple[str, int, int]]] = [
    ("z", 34, 4),
    ("z z", 36, 3),
    ("Z z z", 38, 2),
    ("Z Z z .", 40, 1),
    ("Z Z Z . .", 42, 0),
    ("✦ Z Z Z ✦", 43, 0),
    ("  * z z *", 41, 1),
    ("    . z", 38, 2),
]

# Cyberpunk Banner
ASCII_BANNER: Final[str] = r"""
  ____        ____        _                 ____  _                 
 | __ )  ___ | __ )  ___ (_)     ___  _ __ / ___|| | ___  ___ _ __  
 |  _ \ / _ \|  _ \ / _ \| |____/ _ \| '__|\___ \| |/ _ \/ _ \ '_ \ 
 | |_) | (_) | |_) | (_) | |___| (_) | |    ___) | |  __/  __/ |_) |
 |____/ \___/|____/ \___/|_|    \___/|_|   |____/|_|\___|\___| .__/ 
                                                             |_|    
"""

