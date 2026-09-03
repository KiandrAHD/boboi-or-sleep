"""
Terminal UI module for the boboi-or-sleep application.

Constructs rich layouts, panels, banners, and real-time live animation frames
using the Rich library for a sleek, modern developer terminal aesthetic.
"""

from datetime import datetime
from typing import Optional

from rich.align import Align
from rich.console import Console, Group
from rich.layout import Layout
from rich.panel import Panel
from rich.progress_bar import ProgressBar
from rich.text import Text

from config import (
    APP_NAME,
    APP_TAGLINE,
    APP_VERSION,
    ASCII_BANNER,
    SLEEP_AVATAR_FRAMES,
    ThemeColors,
    ZZZ_OFFSETS,
)
from utils import format_duration, init_terminal_environment


class TerminalUI:
    """Manages all Rich console rendering, layout generation, and interactive UI states."""

    def __init__(self) -> None:
        """Initialize TerminalUI with a standard Rich Console instance and safe encoding."""
        init_terminal_environment()
        self.console: Console = Console(legacy_windows=False)
        self.theme = ThemeColors()

    def print_banner(self) -> None:
        """Render the application banner with version and tagline."""
        banner_text = Text(ASCII_BANNER, style=f"bold {self.theme.PRIMARY}")
        tagline_text = Text(f" v{APP_VERSION} ─ {APP_TAGLINE} ", style=f"bold {self.theme.SECONDARY}")

        panel = Panel(
            Align.center(Group(banner_text, tagline_text)),
            border_style=self.theme.BORDER,
            padding=(0, 2),
        )
        self.console.print(panel)

    def generate_sleeping_canvas(self, frame_idx: int) -> Text:
        """
        Compose the animated sleeping ASCII avatar with dynamically floating 'Zzz'.

        Args:
            frame_idx (int): Current animation tick index.

        Returns:
            Text: Formatted Rich Text with character and overlaid floating Zzz.
        """
        # Select face frame (cycle through available face expressions)
        avatar_frame = SLEEP_AVATAR_FRAMES[(frame_idx // 4) % len(SLEEP_AVATAR_FRAMES)]
        
        # Prepare 2D text canvas
        canvas_lines = [line for line in avatar_frame]
        
        # Calculate floating Zzz position
        zzz_item = ZZZ_OFFSETS[frame_idx % len(ZZZ_OFFSETS)]
        zzz_text, col_offset, row_offset = zzz_item

        # Overlay Zzz on top right of the head if within valid canvas bounds
        if 0 <= row_offset < len(canvas_lines):
            target_line = canvas_lines[row_offset]
            if len(target_line) < col_offset:
                target_line = target_line.ljust(col_offset)
            # Inject Zzz
            canvas_lines[row_offset] = target_line[:col_offset] + f" [bold {self.theme.ACCENT}]{zzz_text}[/]"

        combined_ascii = "\n".join(canvas_lines)
        return Text.from_markup(f"[{self.theme.TEXT}]{combined_ascii}[/]")

    def build_sleep_layout(
        self,
        frame_idx: int,
        elapsed_sec: int,
        total_sec: Optional[int],
        tip_text: str,
    ) -> Layout:
        """
        Build a complete Rich Layout representing the live sleep state.

        Args:
            frame_idx (int): Animation frame index.
            elapsed_sec (int): Total seconds elapsed in sleep mode.
            total_sec (Optional[int]): Target countdown duration in seconds (if any).
            tip_text (str): Motivational rest quote to display in footer.

        Returns:
            Layout: Renderable top-level Rich layout.
        """
        layout = Layout()
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="main", ratio=1),
            Layout(name="progress", size=3),
            Layout(name="footer", size=3),
        )

        # Header: System time, status indicator, application title
        now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status_text = Text()
        status_text.append(f" {APP_NAME} ", style=f"bold {self.theme.PRIMARY}")
        status_text.append(f"[v{APP_VERSION}]", style=f"{self.theme.MUTED}")
        status_text.append(" ─ ")
        status_text.append("● STATUS: SLEEPING / RECHARGING", style=f"bold {self.theme.SUCCESS}")
        status_text.append(f" ─ [{now_str}]", style=f"{self.theme.SUBTEXT}")

        layout["header"].update(
            Panel(
                Align.center(status_text),
                border_style=self.theme.BORDER,
                style=f"on {self.theme.BG_PANEL}",
            )
        )

        # Main Canvas: Animated ASCII avatar with floating Zzz
        canvas_renderable = self.generate_sleeping_canvas(frame_idx)
        subtitle_note = Text("orangnya sedang bobo nyenyak... biarkan dia istirahat", style=f"italic {self.theme.SUBTEXT}")
        
        main_group = Group(
            Align.center(canvas_renderable),
            Text(""),
            Align.center(subtitle_note),
        )

        layout["main"].update(
            Panel(
                main_group,
                title=f"[bold {self.theme.SECONDARY}]💤 REST MODE CANVAS[/]",
                border_style=self.theme.PRIMARY,
                padding=(1, 2),
            )
        )

        # Progress / Timer Panel
        if total_sec and total_sec > 0:
            remaining_sec = max(0, total_sec - elapsed_sec)
            pct = min(1.0, elapsed_sec / total_sec)

            timer_text = Text()
            timer_text.append("Elapsed: ", style=self.theme.SUBTEXT)
            timer_text.append(format_duration(elapsed_sec), style=f"bold {self.theme.TEXT}")
            timer_text.append(" | Remaining: ", style=self.theme.SUBTEXT)
            timer_text.append(format_duration(remaining_sec), style=f"bold {self.theme.WARNING}")
            timer_text.append(f" ({int(pct * 100)}%)", style=f"bold {self.theme.SUCCESS}")

            layout["progress"].update(
                Panel(
                    Align.center(timer_text),
                    border_style=self.theme.BORDER,
                )
            )
        else:
            timer_text = Text()
            timer_text.append("Infinite Sleep Mode | Elapsed Rest: ", style=self.theme.SUBTEXT)
            timer_text.append(format_duration(elapsed_sec), style=f"bold {self.theme.ACCENT}")
            layout["progress"].update(
                Panel(
                    Align.center(timer_text),
                    border_style=self.theme.BORDER,
                )
            )

        # Footer: Motivational tip and exit controls
        footer_text = Text()
        footer_text.append("💡 Tip: ", style=f"bold {self.theme.ACCENT}")
        footer_text.append(f"{tip_text} ", style=self.theme.TEXT)
        footer_text.append("─ [Press Ctrl+C to Wake Up / Exit]", style=f"bold {self.theme.DANGER}")

        layout["footer"].update(
            Panel(
                Align.center(footer_text),
                border_style=self.theme.BORDER,
            )
        )

        return layout

    def show_wake_up_summary(self, elapsed_sec: int) -> None:
        """
        Display a stylish exit summary after the user wakes up the character.

        Args:
            elapsed_sec (int): Total seconds rested during the session.
        """
        duration_formatted = format_duration(elapsed_sec)
        
        content = Text()
        content.append("\n🌅 Selamat Pagi / Selamat Bangun!\n", style=f"bold {self.theme.SUCCESS}")
        content.append("Karaktermu telah beristirahat selama: ", style=self.theme.TEXT)
        content.append(f"{duration_formatted}\n\n", style=f"bold {self.theme.ACCENT}")
        content.append("Otak segar, energi terisi penuh. Siap ngoding & taklukkan bug kembali! 🚀\n", style=self.theme.SUBTEXT)

        summary_panel = Panel(
            Align.center(content),
            title=f"[bold {self.theme.PRIMARY}]⚡ REST SESSION COMPLETE[/]",
            border_style=self.theme.SUCCESS,
            padding=(1, 4),
        )
        self.console.print(summary_panel)

    def show_error(self, message: str) -> None:
        """
        Display an error message in a styled warning panel.

        Args:
            message (str): Description of the error.
        """
        error_panel = Panel(
            Text(f"❌ {message}", style=f"bold {self.theme.DANGER}"),
            title="[bold red]ERROR[/]",
            border_style=self.theme.DANGER,
        )
        self.console.print(error_panel)

