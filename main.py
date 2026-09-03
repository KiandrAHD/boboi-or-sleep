"""
Main application entry point for boboi-or-sleep.

Provides CLI argument parsing, interactive session initialization,
and real-time Rich Live TUI animation management.
"""

import argparse
import sys
import time
from typing import Optional

from rich.live import Live
from rich.prompt import Prompt

from config import (
    APP_NAME,
    APP_TAGLINE,
    APP_VERSION,
    DEFAULT_FPS,
    DEFAULT_SLEEP_DURATION_SEC,
)
from ui import TerminalUI
from utils import (
    clear_screen,
    get_random_sleep_tip,
    parse_time_input,
    safe_exit,
)


def parse_cli_args() -> argparse.Namespace:
    """
    Parse command line arguments for the application.

    Returns:
        argparse.Namespace: Parsed CLI options.
    """
    parser = argparse.ArgumentParser(
        prog="boboi-or-sleep",
        description=f"{APP_NAME} v{APP_VERSION} - {APP_TAGLINE}",
    )
    parser.add_argument(
        "-t",
        "--time",
        type=str,
        default=None,
        help="Durasi istirahat/tidur (contoh: '25m', '1h', '30s', atau detik '1800').",
    )
    parser.add_argument(
        "-i",
        "--infinite",
        action="store_true",
        help="Jalankan mode tidur tanpa batas waktu (sampai dihentikan dengan Ctrl+C).",
    )
    parser.add_argument(
        "--fps",
        type=int,
        default=DEFAULT_FPS,
        help=f"Target frame rate per detik untuk animasi (default: {DEFAULT_FPS}).",
    )
    return parser.parse_args()


def run_sleep_session(
    ui: TerminalUI,
    total_duration_sec: Optional[int],
    fps: int,
) -> None:
    """
    Execute the real-time interactive sleep animation loop using Rich Live.

    Args:
        ui (TerminalUI): Instance of TerminalUI for rendering frames.
        total_duration_sec (Optional[int]): Total target rest time in seconds, or None for infinite.
        fps (int): Frame rate (ticks per second) for the animation.
    """
    frame_idx: int = 0
    start_time: float = time.time()
    tip_text: str = get_random_sleep_tip()
    last_tip_change: float = start_time
    tip_interval_sec: float = 20.0  # Rotate tip every 20 seconds
    delay_per_frame: float = 1.0 / max(1, fps)

    try:
        # Initial frame build
        initial_layout = ui.build_sleep_layout(
            frame_idx=0,
            elapsed_sec=0,
            total_sec=total_duration_sec,
            tip_text=tip_text,
        )

        with Live(
            initial_layout,
            console=ui.console,
            refresh_per_second=fps,
            screen=True,
            transient=False,
        ) as live_display:
            while True:
                now = time.time()
                elapsed_sec = int(now - start_time)

                # Rotate wellness tip periodically
                if now - last_tip_change > tip_interval_sec:
                    tip_text = get_random_sleep_tip()
                    last_tip_change = now

                # Check if countdown timer completed
                if total_duration_sec is not None and elapsed_sec >= total_duration_sec:
                    break

                # Update live layout frame
                current_layout = ui.build_sleep_layout(
                    frame_idx=frame_idx,
                    elapsed_sec=elapsed_sec,
                    total_sec=total_duration_sec,
                    tip_text=tip_text,
                )
                live_display.update(current_layout)

                frame_idx += 1
                time.sleep(delay_per_frame)

    except KeyboardInterrupt:
        # Graceful wake-up on Ctrl+C
        pass

    final_elapsed = int(time.time() - start_time)
    clear_screen()
    ui.show_wake_up_summary(final_elapsed)


def main() -> None:
    """
    Main entrypoint procedure: handles argument parsing, interactive menu,
    and starts the sleep session.
    """
    args = parse_cli_args()
    ui = TerminalUI()

    target_duration: Optional[int] = None

    if args.infinite:
        target_duration = None
    elif args.time:
        parsed_sec = parse_time_input(args.time)
        if parsed_sec is None:
            ui.show_error(f"Format durasi '{args.time}' tidak valid! Gunakan format seperti '25m', '1h', '30s', dsb.")
            safe_exit(1)
        target_duration = parsed_sec
    else:
        # Interactive mode prompt
        clear_screen()
        ui.print_banner()

        ui.console.print(
            "\n[bold #89b4fa]💤 Mode Istirahat / Sleep Timer[/]\n"
            "Pilih durasi istirahat untuk si Boboi:\n"
            " • [bold green]1[/] : Pomodoro Break (5 Menit)\n"
            " • [bold green]2[/] : Power Nap (20 Menit)\n"
            " • [bold green]3[/] : Sleep Mode Standar (30 Menit)\n"
            " • [bold green]4[/] : Custom Duration (masukkan sendiri, cth: 45m, 1h)\n"
            " • [bold green]5[/] : Infinite Sleep (sampai ditekan Ctrl+C)\n"
        )

        choice = Prompt.ask(
            "[bold #cba6f7]Pilih opsi[/]",
            choices=["1", "2", "3", "4", "5"],
            default="3",
        )

        if choice == "1":
            target_duration = 5 * 60
        elif choice == "2":
            target_duration = 20 * 60
        elif choice == "3":
            target_duration = DEFAULT_SLEEP_DURATION_SEC
        elif choice == "4":
            custom_input = Prompt.ask("[bold #f9e2af]Masukkan durasi (cth: 15m, 45s, 1h30m)[/]")
            parsed_custom = parse_time_input(custom_input)
            while parsed_custom is None:
                ui.console.print("[bold red]Format salah![/] Contoh: 25m atau 1h")
                custom_input = Prompt.ask("[bold #f9e2af]Masukkan durasi[/]")
                parsed_custom = parse_time_input(custom_input)
            target_duration = parsed_custom
        elif choice == "5":
            target_duration = None

    run_sleep_session(ui=ui, total_duration_sec=target_duration, fps=args.fps)


if __name__ == "__main__":
    main()

