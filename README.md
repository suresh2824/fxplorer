# fxplorer — a VS Code-style file explorer for your terminal

> Install it and run **`fx`**.

> An interactive, single-column file tree that **expands folders inline** and
> **shows every file** — the one combination that mainstream terminal file
> managers don't give you. Runs anywhere Python does, including over SSH/tmux.

![license](https://img.shields.io/badge/license-MIT-green)
![python](https://img.shields.io/badge/python-3.8%2B-blue)
![built with Textual](https://img.shields.io/badge/built%20with-Textual-7B2FF7)

![fxplorer in action](docs/demo.gif)

```text
 🗂  /home/you/project
📂 project
├── 📁 .git
├── 📁 src
├── 📁 tests
├── 📄 .gitignore
├── 📄 pyproject.toml         ● M
├── 📄 README.md
└── 📄 LICENSE
 q Quit   ⌫ Up dir   o Into dir   . Hidden   r Reload
```

---

## Why fx?

Terminal file managers come in two flavours, and each forces a compromise:

- **Miller-column browsers** (yazi, ranger, lf, nnn) show everything, but you
  *drill in* — opening a folder replaces the view, so you never see the whole
  shape at once.
- **Fit-to-screen trees** (broot) expand inline, but to fit the screen they
  **trim** entries and show `N unlisted` summaries — you don't see everything.

What most people actually want is the **VS Code Explorer**: a single column
where you click a folder and its children appear *indented below it*, the parent
stays visible, **nothing is ever hidden or summarised**, and long lists just
scroll. That's exactly what `fx` does.

| | Inline-expand tree | Shows everything (no summaries) |
|---|:---:|:---:|
| **fx** | ✅ | ✅ |
| yazi / ranger / lf | ❌ (drill-in) | ✅ |
| broot | ✅ | ❌ (trims to fit) |
| VS Code Explorer | ✅ | ✅ |

## Features

- 🌳 **Inline-expand tree** — folders open in place, parents stay visible.
- 👁️ **Shows everything** — hidden files on by default, full contents, no trimming.
- 📁 **Folders first**, natural sort.
- 🔀 **Git badges** — `● M` / `● A` / `● ??` on changed files inside a repo.
- ✏️ **Open files in your editor** — respects `$VISUAL` / `$EDITOR` (falls back
  to micro → nano → vim → vi).
- ⬆️⬇️ **Re-root navigation** — `Backspace` up a directory, `o` into one.
- 🖱️ **Mouse + keyboard**, and it works happily over **SSH / tmux**.
- 🪶 Tiny: ~150 lines of Python on top of [Textual](https://textual.textualize.io/).

## Requirements

- **Python 3.8+**
- [Textual](https://github.com/Textualize/textual) (installed automatically)
- A terminal editor for opening files (optional) — `micro`, `nano`, `vim`, … any `$EDITOR`.

## Installation

### With pipx (recommended — isolated, on your PATH)

```bash
pipx install git+https://github.com/suresh2824/fxplorer.git
```

### With pip

```bash
pip install --user git+https://github.com/suresh2824/fxplorer.git
```

### From source

```bash
git clone https://github.com/suresh2824/fxplorer.git
cd fxplorer
python3 -m venv .venv && . .venv/bin/activate
pip install -e .
```

Either way you get an `fx` command on your PATH.

## Usage

```bash
fx              # open the current directory
fx ~/projects   # open a specific directory
fx --version
fx --help
```

### Keybindings

| Key | Action |
|---|---|
| `↑` / `↓` | Move selection |
| `Enter` / `→` / click | Expand a folder **inline** · open a file in your editor |
| `←` | Collapse the current folder |
| `o` | **Re-root into** the selected folder (go down a level) |
| `Backspace` | **Go up** a directory (re-root to parent) |
| `.` | Toggle hidden files |
| `r` | Reload the tree (refresh git status too) |
| `q` / `Ctrl+C` | Quit |

`Enter`/`→` expand a folder *inline* (parent stays). `o` and `Backspace` change
the **root** of the tree — handy for diving into / climbing out of deep trees.

## Configuration

`fx` is intentionally zero-config. The two things you might tweak live in your
environment, not a config file:

- **Editor for opening files** — set `$VISUAL` or `$EDITOR`:
  ```bash
  export EDITOR=micro     # or nano, vim, hx, …
  ```
- **Hidden files** show by default; press `.` to hide them for the session.

## How it works

`fx` is a thin, opinionated layer over Textual's `DirectoryTree` widget — which
already does lazy, inline, scrollable tree expansion natively. `fx` adds:
show-hidden by default, git-status badges (`render_label`), open-in-`$EDITOR`
(via the app's `suspend()`), and `Backspace`/`o` re-rooting. That's the whole
trick: stand on a great TUI framework instead of reimplementing a file manager.

## Roadmap

- File preview pane
- Size / mtime columns (toggleable)
- Bookmarks / favourite directories
- Create / rename / delete / move operations
- Configurable theme & keybindings

## Contributing

Issues and PRs welcome. Keep it small and dependency-light. To run locally:

```bash
git clone https://github.com/suresh2824/fxplorer.git
cd fxplorer && python3 -m venv .venv && . .venv/bin/activate && pip install -e .
fx .
```

## A note from the author

👋 This is my first open-source project. I built `fx` because I wanted it to
exist — VS Code's file tree, in my terminal. If it's useful to you, that
genuinely makes my day. Issues, ideas, and PRs are very welcome.

## License

[MIT](LICENSE) © 2026 Suresh. Built with [Textual](https://textual.textualize.io/).
