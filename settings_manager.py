#!/usr/bin/env python3
"""
settings_manager.py - small interactive tool to toggle auto-launch and set delay_seconds
"""
import json, os

SETTINGS_PATH = "settings.json"
DEFAULT_SETTINGS = {"auto_launch_after_preview": True, "delay_seconds": 0.5}

def load_settings():
    if not os.path.exists(SETTINGS_PATH):
        with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_SETTINGS, f, indent=2)
        return dict(DEFAULT_SETTINGS)
    with open(SETTINGS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_settings(settings):
    with open(SETTINGS_PATH, "w", encoding="utf-8") as f:
        json.dump(settings, f, indent=2)
    print(f"Saved settings to {SETTINGS_PATH}")

def prompt_yes_no(prompt, default):
    d = "Y" if default else "N"
    resp = input(f"{prompt} (y/N) [{d}]: ").strip().lower()
    if resp == "": return default
    return resp in ("y", "yes")

def main():
    settings = load_settings()
    print("Current settings:")
    print(f"  auto_launch_after_preview: {settings.get('auto_launch_after_preview')}")
    print(f"  delay_seconds: {settings.get('delay_seconds')}\n")
    if prompt_yes_no("Toggle auto_launch_after_preview?", settings.get("auto_launch_after_preview")):
        settings["auto_launch_after_preview"] = not settings.get("auto_launch_after_preview")
        print("Toggled ->", settings["auto_launch_after_preview"])
    new_delay = input(f"Set delay_seconds (current {settings.get('delay_seconds')}). Leave blank to keep: ").strip()
    if new_delay != "":
        try:
            dval = float(new_delay)
            if dval < 0:
                print("Delay cannot be negative; ignoring.")
            else:
                settings["delay_seconds"] = dval
                print("Set delay_seconds ->", dval)
        except ValueError:
            print("Invalid number; keeping current.")
    save_settings(settings)

if __name__ == "__main__":
    main()
