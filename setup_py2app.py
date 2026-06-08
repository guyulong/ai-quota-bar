"""Setup script for building AI Quota Bar as a standalone macOS .app via py2app."""
from setuptools import setup

APP = ["app.py"]
DATA_FILES = []
OPTIONS = {
    "argv_emulation": False,
    "plist": {
        "CFBundleName": "AI Quota Bar",
        "CFBundleDisplayName": "AI Quota Bar",
        "CFBundleIdentifier": "com.aitokentools.ai-quota-bar",
        "CFBundleVersion": "1.0.0",
        "CFBundleShortVersionString": "1.0.0",
        "LSUIElement": True,  # No Dock icon
    },
    "packages": ["rumps"],
    "iconfile": None,
}

setup(
    name="AI Quota Bar",
    app=APP,
    data_files=DATA_FILES,
    options={"py2app": OPTIONS},
    setup_requires=["py2app"],
)
