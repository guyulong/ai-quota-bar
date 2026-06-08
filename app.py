#!/usr/bin/env python3
"""AI Quota Bar - macOS menu bar app for Codex token usage monitoring."""

import sqlite3
from datetime import datetime
from pathlib import Path

import rumps

# ── Paths ──────────────────────────────────────────────────────────────────
CODEX_DB = Path.home() / ".codex" / "state_5.sqlite"

# ── Codex data reader ──────────────────────────────────────────────────────

def fetch_codex():
    """Read Codex usage from local SQLite."""
    if not CODEX_DB.exists():
        return None
    try:
        conn = sqlite3.connect(str(CODEX_DB), timeout=5)
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*), SUM(tokens_used) FROM threads")
        row = cur.fetchone()
        sessions = row[0] or 0
        tokens = row[1] or 0
        conn.close()
        if tokens >= 1_000_000:
            t = f"{tokens / 1_000_000:.1f}M"
        elif tokens >= 1_000:
            t = f"{tokens / 1_000:.1f}K"
        else:
            t = str(tokens)
        return {"tokens": t, "raw": tokens, "sessions": sessions}
    except Exception:
        return None


# ── App ────────────────────────────────────────────────────────────────────

class QuotaBar(rumps.App):
    def __init__(self):
        data = fetch_codex()
        title = f"⚡ {data['tokens']}" if data else "⚡ —"
        super().__init__(title, quit_button=None)
        self.data = data
        self._rebuild()
        self.timer = rumps.Timer(self.on_refresh, 300)
        self.timer.start()

    def _rebuild(self):
        items = []
        d = self.data
        if d:
            items.append(rumps.MenuItem(f"⚡ Codex: {d['tokens']} tokens"))
            items.append(rumps.MenuItem(f"📊 {d['sessions']} 个会话"))
        else:
            items.append(rumps.MenuItem("⚡ Codex: 未找到数据"))

        items.append(rumps.separator)
        items.append(rumps.MenuItem(f"🔄 {datetime.now().strftime('%H:%M:%S')}"))
        items.append(rumps.separator)
        items.append(rumps.MenuItem("刷新", callback=self.on_refresh))
        items.append(rumps.MenuItem("退出", callback=self.on_quit))

        self.menu.clear()
        for item in items:
            if item is rumps.separator:
                self.menu.add(rumps.separator)
            else:
                self.menu[item.title] = item

    def on_refresh(self, _):
        self.data = fetch_codex()
        if self.data:
            self.title = f"⚡ {self.data['tokens']}"
        self._rebuild()

    def on_quit(self, _):
        rumps.quit_application()


def main():
    QuotaBar().run()


if __name__ == "__main__":
    main()
