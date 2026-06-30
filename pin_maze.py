#!/usr/bin/env python3
"""
PIN-Based Filesystem Maze
=========================
A fun, experimental project that hides files behind a 4-digit PIN path.

The PIN is represented as a directory tree:
    PIN 4660 -> base/4/6/6/0/secret.txt

Usage:
    python pin_maze.py --base ./vault --file ./secret.txt --pin 4660
    python pin_maze.py --base ./vault --file ./secret.txt --pin 4660 --decoys 3
"""

import argparse
import logging
import os
import random
import shutil
import sys
from datetime import datetime
from pathlib import Path

# ─── Colorful Output ─────────────────────────────────────────────────────────

class Colors:
    """ANSI escape codes for terminal colors."""
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    GRAY    = "\033[90m"

    @staticmethod
    def disable():
        """Disable colors (for non-supporting terminals)."""
        for attr in dir(Colors):
            if not attr.startswith("_") and attr != "disable":
                setattr(Colors, attr, "")


def banner():
    """Print a colorful banner."""
    print(f"""
{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════╗
║          🔐 PIN-BASED FILESYSTEM MAZE 🔐         ║
║         Hide your files behind a PIN path        ║
╚══════════════════════════════════════════════════╝{Colors.RESET}
""")


def step(msg):
    """Print a step message."""
    print(f"  {Colors.YELLOW}▶{Colors.RESET} {msg}")


def ok(msg):
    """Print a success message."""
    print(f"  {Colors.GREEN}✔{Colors.RESET} {msg}")


def warn(msg):
    """Print a warning message."""
    print(f"  {Colors.YELLOW}⚠{Colors.RESET} {msg}")


def err(msg):
    """Print an error message."""
    print(f"  {Colors.RED}✘{Colors.RESET} {msg}")


def info(msg):
    """Print an info message."""
    print(f"  {Colors.CYAN}ℹ{Colors.RESET} {msg}")


def tree_line(msg):
    """Print a tree-drawing line."""
    print(f"    {Colors.GRAY}{msg}{Colors.RESET}")


# ─── Logging Setup ───────────────────────────────────────────────────────────

def setup_logging(base_dir: Path) -> tuple[logging.Logger, Path]:
    """Set up logging to both file and console."""
    log_dir = base_dir / ".pin_maze_logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = log_dir / f"pin_maze_{timestamp}.log"

    logger = logging.getLogger("pin_maze")
    logger.setLevel(logging.DEBUG)

    # File handler — detailed
    fh = logging.FileHandler(log_file, encoding="utf-8")
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(
        "%(asctime)s │ %(levelname)-8s │ %(message)s",
        datefmt="%H:%M:%S"
    ))
    logger.addHandler(fh)

    return logger, log_file


# ─── Decoy Generator ─────────────────────────────────────────────────────────

DECOY_NAMES = [
    "notes.txt", "readme.md", "backup.zip", "image.png", "photo.jpg",
    "document.pdf", "data.csv", "config.json", "temp.tmp", "archive.rar",
    "report.docx", "budget.xlsx", "music.mp3", "video.mp4", "script.sh",
    "log.txt", "dump.sql", "export.xml", "cache.dat", "settings.ini",
]

DECOY_CONTENTS = [
    "This is a placeholder file.\nNothing to see here.",
    "TODO: Clean up this folder later.\n- [ ] Sort files\n- [ ] Delete old data",
    "Backup created on 2024-01-15\nStatus: COMPLETE",
    "Error log:\nNo errors found.\nSystem operational.",
    "CONFIDENTIAL — DO NOT DISTRIBUTE\nJust kidding. Or am I?",
    "Meeting notes:\n- Discussed Q3 targets\n- Team lunch on Friday\n- New project kickoff",
    "Lorem ipsum dolor sit amet, consectetur adipiscing elit.",
    "Version 2.1.4\nRelease notes:\n- Bug fixes\n- Performance improvements",
]


def generate_decoys(path: Path, count: int, logger: logging.Logger):
    """Generate decoy files in a given directory."""
    if count <= 0:
        return

    selected_names = random.sample(DECOY_NAMES, min(count, len(DECOY_NAMES)))
    for name in selected_names:
        decoy_path = path / name
        content = random.choice(DECOY_CONTENTS)
        decoy_path.write_text(content, encoding="utf-8")
        logger.debug(f"Decoy created: {decoy_path}")


# ─── Maze Builder ────────────────────────────────────────────────────────────

def validate_pin(pin: str) -> bool:
    """Validate that the PIN is exactly 4 digits."""
    return len(pin) == 4 and pin.isdigit()


def build_maze(
    base_dir: Path,
    file_path: Path,
    pin: str,
    decoy_count: int,
    logger: logging.Logger,
) -> Path:
    """
    Build the PIN-based filesystem maze.

    Creates the full directory tree and places the file at the PIN path.
    Also creates decoy branches at each level for confusion.
    """
    # Validate inputs
    if not file_path.exists():
        err(f"Source file not found: {file_path}")
        logger.error(f"Source file not found: {file_path}")
        sys.exit(1)

    if not validate_pin(pin):
        err(f"Invalid PIN '{pin}'. Must be exactly 4 digits.")
        logger.error(f"Invalid PIN '{pin}'. Must be exactly 4 digits.")
        sys.exit(1)

    # Create base directory
    base_dir.mkdir(parents=True, exist_ok=True)
    logger.info(f"Base directory: {base_dir}")
    logger.info(f"Source file: {file_path}")
    logger.info(f"PIN: {pin}")
    logger.info(f"Decoys per level: {decoy_count}")

    print()
    step(f"Building maze in {Colors.BOLD}{base_dir}{Colors.RESET}")
    step(f"Hiding {Colors.BOLD}{file_path.name}{Colors.RESET} behind PIN {Colors.BOLD}{Colors.GREEN}{pin}{Colors.RESET}")
    print()

    # Build the FULL recursive tree: every folder gets 0-9 at every level
    # Level 1: 10 folders, Level 2: 100, Level 3: 1000, Level 4: 10000
    def _build_tree(parent: Path, depth: int, max_depth: int):
        """Recursively create 0-9 folders up to max_depth levels."""
        if depth > max_depth:
            return
        for d in range(10):
            folder = parent / str(d)
            folder.mkdir(parents=True, exist_ok=True)
            logger.debug(f"Level {depth}: Created {folder}")
            _build_tree(folder, depth + 1, max_depth)

    pin_depth = len(pin)
    _build_tree(base_dir, 1, pin_depth)

    # Walk the PIN path to find the target folder
    current_path = base_dir
    for digit in pin:
        current_path = current_path / digit

    # Add decoy files to ALL leaf folders except the PIN path
    def _add_decoys(parent: Path, depth: int, max_depth: int):
        """Add decoy files to leaf folders, skipping the PIN target."""
        if depth == max_depth:
            if parent != current_path:
                generate_decoys(parent, decoy_count, logger)
            return
        for d in range(10):
            child = parent / str(d)
            _add_decoys(child, depth + 1, max_depth)

    _add_decoys(base_dir, 1, pin_depth)

    # Move the file to the final destination
    destination = current_path / file_path.name
    shutil.move(str(file_path), str(destination))
    logger.info(f"File moved to: {destination}")

    # Add some decoy files in the final directory too (so it's not obvious)
    generate_decoys(current_path, min(decoy_count, 3), logger)

    return destination


def print_tree(base_dir: Path, pin: str, max_depth: int = 5):
    """Print a visual tree of the maze structure."""
    print(f"\n{Colors.BOLD}📂 Maze Structure:{Colors.RESET}\n")

    def _tree(path: Path, prefix: str = "", depth: int = 0):
        if depth > max_depth:
            return

        entries = sorted(path.iterdir(), key=lambda e: (e.is_file(), e.name))
        for i, entry in enumerate(entries):
            is_last = i == len(entries) - 1
            connector = "└── " if is_last else "├── "
            icon = "📁" if entry.is_dir() else "📄"

            # Highlight the PIN path
            relative = entry.relative_to(base_dir)
            parts = relative.parts
            is_on_path = False
            if len(parts) <= len(pin):
                is_on_path = all(parts[j] == pin[j] for j in range(len(parts)))

            if is_on_path:
                name = f"{Colors.GREEN}{Colors.BOLD}{entry.name}{Colors.RESET}"
            else:
                name = f"{Colors.DIM}{entry.name}{Colors.RESET}"

            tree_line(f"{prefix}{connector}{icon} {name}")

            if entry.is_dir():
                extension = "    " if is_last else "│   "
                _tree(entry, prefix + extension, depth + 1)

    _tree(base_dir)
    print()


def print_summary(base_dir: Path, file_path: Path, pin: str, destination: Path, log_file: Path):
    """Print a colorful summary of what was done."""
    total_dirs = sum(1 for _ in base_dir.rglob("*") if _.is_dir())
    total_files = sum(1 for _ in base_dir.rglob("*") if _.is_file())

    print(f"""{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════╗
║                  📊 SUMMARY                     ║
╚══════════════════════════════════════════════════╝{Colors.RESET}

  {Colors.GREEN}✔{Colors.RESET} {Colors.BOLD}File Hidden:{Colors.RESET}     {file_path.name}
  {Colors.GREEN}✔{Colors.RESET} {Colors.BOLD}PIN:{Colors.RESET}              {Colors.GREEN}{Colors.BOLD}{pin}{Colors.RESET}
  {Colors.GREEN}✔{Colors.RESET} {Colors.BOLD}Hidden Path:{Colors.RESET}     {destination}
  {Colors.GREEN}✔{Colors.RESET} {Colors.BOLD}Total Folders:{Colors.RESET}   {total_dirs}
  {Colors.GREEN}✔{Colors.RESET} {Colors.BOLD}Total Files:{Colors.RESET}     {total_files}
  {Colors.GREEN}✔{Colors.RESET} {Colors.BOLD}Log File:{Colors.RESET}        {log_file}

{Colors.YELLOW}💡 To retrieve your file:{Colors.RESET}
  {Colors.GRAY}cd {base_dir}/{"/".join(pin)}/{Colors.RESET}

""")


# ─── Main ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="🔐 PIN-Based Filesystem Maze — Hide files behind a 4-digit PIN path",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --base ./vault --file ./secret.txt --pin 4660
  %(prog)s --base ./vault --file ./secret.txt --pin 1234 --decoys 5
  %(prog)s --base ./my_maze --file ./photo.jpg --pin 0000 --no-color
        """
    )

    parser.add_argument(
        "--base", "-b",
        required=True,
        help="Base directory where the maze will be created"
    )
    parser.add_argument(
        "--file", "-f",
        required=True,
        help="Path to the file you want to hide"
    )
    parser.add_argument(
        "--pin", "-p",
        required=True,
        help="4-digit PIN (e.g., 4660)"
    )
    parser.add_argument(
        "--decoys", "-d",
        type=int,
        default=3,
        help="Number of decoy branches per level (default: 3)"
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable colorful output"
    )
    parser.add_argument(
        "--quiet", "-q",
        action="store_true",
        help="Suppress non-essential output"
    )

    args = parser.parse_args()

    # Disable colors if requested or not a tty
    if args.no_color or not sys.stdout.isatty():
        Colors.disable()

    if not args.quiet:
        banner()

    # Resolve paths
    base_dir = Path(args.base).resolve()
    file_path = Path(args.file).resolve()
    pin = args.pin

    # Set up logging
    logger, log_file = setup_logging(base_dir)
    logger.info("=" * 50)
    logger.info("PIN-Based Filesystem Maze — Session Started")
    logger.info("=" * 50)

    if not args.quiet:
        info(f"Base directory: {base_dir}")
        info(f"Source file:   {file_path}")
        info(f"PIN:           {pin}")
        info(f"Decoys/level:  {args.decoys}")
        print()

    try:
        # Build the maze
        destination = build_maze(base_dir, file_path, pin, args.decoys, logger)

        if not args.quiet:
            # Show the tree
            print_tree(base_dir, pin)

            # Show summary
            print_summary(base_dir, file_path, pin, destination, log_file)

        logger.info("Maze built successfully!")
        logger.info(f"File hidden at: {destination}")

    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}⚠ Interrupted by user.{Colors.RESET}")
        logger.warning("Interrupted by user")
        sys.exit(130)
    except Exception as e:
        err(f"Something went wrong: {e}")
        logger.exception(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
