"""Windows スタートアップ (HKCU\\...\\Run) 登録の管理。tracker のトレイメニューと dashboard から共用。"""

import sys
import winreg
from pathlib import Path

RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"
APP_NAME = "ActivityTracker"

PYTHONW = Path(sys.executable).with_name("pythonw.exe")
COMMAND = f'"{PYTHONW}" "{Path(__file__).parent / "tracker.py"}"'


def registered_command() -> str | None:
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as k:
            return winreg.QueryValueEx(k, APP_NAME)[0]
    except OSError:
        return None


def enable():
    if not PYTHONW.exists():
        raise FileNotFoundError(f"pythonw.exe が見つかりません: {PYTHONW}")
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as k:
        winreg.SetValueEx(k, APP_NAME, 0, winreg.REG_SZ, COMMAND)


def disable():
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as k:
            winreg.DeleteValue(k, APP_NAME)
    except FileNotFoundError:
        pass
