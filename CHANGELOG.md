# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/).

## [0.1.0] — 2026-06-15

Initial release.

### Added
- Single-column, **inline-expand** file tree (folders open in place — VS Code style).
- Shows **everything**: hidden files and full directory contents, nothing summarised.
- Folders sorted first, natural ordering.
- **Git status badges** (`● M` / `● A` / `● ??`) on changed files inside a repo.
- Open a file in your editor (`$VISUAL` / `$EDITOR`, falling back to micro/nano/vim/vi).
- Navigation: `Enter`/`→`/click to expand inline, `o` to re-root into a folder,
  `Backspace` to go up a directory.
- `.` toggles hidden files, `r` reloads, `q` quits. Full mouse support.
- Works over SSH / inside tmux.
