#!/usr/bin/env python3
"""fx — a VS Code-style file explorer for the terminal.

Single column · inline-expand tree (folders open in place) · shows EVERYTHING
(nothing summarised) · folders-first · git badges · opens files READ-ONLY in a pager.

File viewing is VIEW-ONLY: a clicked file opens in `bat` (or `less`), never an
editor, so a click can never drop you into an unquittable edit session. `q` always
returns to the tree.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
from pathlib import Path

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.reactive import reactive
from textual.widgets import DirectoryTree, Footer, Static

__version__ = "0.1.0"


def _viewer(path: str) -> list[str]:
    """Build a VIEW-ONLY pager command for a file.

    Prefer `bat` (syntax highlight + line numbers); fall back to `less`. Both quit
    cleanly with `q` — there is no editor, so a click can never trap you in an
    unquittable edit session (e.g. micro's Ctrl+Q gets swallowed by tmux/SSH flow
    control). Paging is forced so even short files stay on screen until you press
    `q`; otherwise the TUI repaint on resume would wipe them instantly.
    """
    bat = os.path.expanduser("~/.local/bin/bat")
    if not os.path.exists(bat):
        bat = shutil.which("bat") or ""
    if bat:
        return [bat, "--paging=always", "--style=numbers,changes,header", path]
    return ["less", "-R", path]


def git_status(start: Path) -> dict[str, str]:
    """Map resolved absolute path -> short git status code, for the repo at `start`."""
    try:
        top = subprocess.run(
            ["git", "-C", str(start), "rev-parse", "--show-toplevel"],
            capture_output=True, text=True, timeout=5,
        )
        if top.returncode != 0:
            return {}
        repo = Path(top.stdout.strip())
        out = subprocess.run(
            ["git", "-C", str(repo), "status", "--porcelain"],
            capture_output=True, text=True, timeout=10,
        ).stdout
        status: dict[str, str] = {}
        for line in out.splitlines():
            if len(line) > 3:
                code = line[:2].strip()
                rel = line[3:].strip().strip('"')
                try:
                    status[str((repo / rel).resolve())] = code
                except Exception:
                    pass
        return status
    except Exception:
        return {}


class FXTree(DirectoryTree):
    """DirectoryTree that can show hidden files and paints git status badges."""

    show_hidden: reactive[bool] = reactive(True)

    def __init__(self, path: str, owner: "FX") -> None:
        super().__init__(path)
        self._owner = owner

    def filter_paths(self, paths):
        if self.show_hidden:
            return list(paths)
        return [p for p in paths if not p.name.startswith(".")]

    def render_label(self, node, base_style, style) -> Text:
        label = super().render_label(node, base_style, style)
        data = getattr(node, "data", None)
        path = getattr(data, "path", None)
        if path is not None:
            code = self._owner.git.get(str(Path(path).resolve()))
            if code:
                color = {"M": "#d7af5f", "A": "green", "D": "red",
                         "??": "green", "R": "blue"}.get(code, "cyan")
                label = label.copy()
                label.append("  ")
                label.append("● " + code, style=color)
        return label


class FX(App):
    """The application: a single-column, inline-expand file explorer."""

    CSS = """
    Screen { layout: vertical; }
    #crumb { height: 1; background: #2b3a4a; color: #d7e0ea;
             padding: 0 1; text-style: bold; }
    DirectoryTree { width: 1fr; height: 1fr; }
    """
    BINDINGS = [
        Binding("q", "quit", "Quit"),
        Binding("backspace", "up", "Up dir"),
        Binding("o", "into", "Into dir"),
        Binding("full_stop", "toggle_hidden", "Hidden"),
        Binding("r", "reload", "Reload"),
    ]

    def __init__(self, start: Path) -> None:
        super().__init__()
        self.root = start.resolve()
        self.git = git_status(self.root)

    def compose(self) -> ComposeResult:
        self.bar = Static(self._crumb(), id="crumb")
        yield self.bar
        self.dtree = FXTree(str(self.root), self)
        yield self.dtree
        yield Footer()

    def _crumb(self) -> str:
        return f"🗂  {self.root}"

    def on_mount(self) -> None:
        self.dtree.focus()

    # Enter/click on a file -> view READ-ONLY in a pager (suspend the TUI, view, return).
    def on_directory_tree_file_selected(self, event: DirectoryTree.FileSelected) -> None:
        path = str(event.path)
        with self.suspend():
            subprocess.run(_viewer(path))
        self.dtree.reload()

    def action_up(self) -> None:
        parent = self.root.parent
        if parent == self.root:
            self.bell()
            return
        self._reroot(parent)

    def action_into(self) -> None:
        node = self.dtree.cursor_node
        path = getattr(getattr(node, "data", None), "path", None)
        if path and Path(path).is_dir():
            self._reroot(Path(path))
        else:
            self.bell()

    def _reroot(self, path: Path) -> None:
        self.root = path.resolve()
        self.git = git_status(self.root)
        self.dtree.path = str(self.root)
        self.dtree.reload()
        self.bar.update(self._crumb())

    def action_toggle_hidden(self) -> None:
        self.dtree.show_hidden = not self.dtree.show_hidden
        self.dtree.reload()

    def action_reload(self) -> None:
        self.git = git_status(self.root)
        self.dtree.reload()


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="fx",
        description="A VS Code-style inline-expand file explorer for the terminal.",
    )
    parser.add_argument("path", nargs="?", default=".",
                        help="directory to open (default: current directory)")
    parser.add_argument("--version", action="version",
                        version=f"fx {__version__}")
    args = parser.parse_args()

    start = Path(args.path).expanduser()
    if not start.is_dir():
        start = start.parent if start.exists() else Path.cwd()
    FX(start).run()


if __name__ == "__main__":
    main()
