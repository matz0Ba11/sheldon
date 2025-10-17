#!/usr/bin/env python3
"""
styles/edit_colors.py
Interactive color editor for Sheldon.

Run:
    python styles/edit_colors.py
"""
from styles.colors import ANSI, COLOR_MAP, save_overrides, set_colors

ROLES = list(COLOR_MAP.keys())
COLOR_NAMES = list(ANSI.keys())

def list_current():
    print("\nCurrent color roles:")
    for r in ROLES:
        print(f" - {r}: {COLOR_MAP[r]}")
    print("")

def list_colors():
    print("\nAvailable colors:")
    for name in COLOR_NAMES:
        print(f" - {name}")
    print("")

def prompt_role():
    while True:
        r = input("Enter role to change (or 'list' to see roles, 'colors' to see colors, 'done' to save): ").strip()
        if r in ("done","exit","quit"): return None
        if r == "list": list_current(); continue
        if r == "colors": list_colors(); continue
        if r in ROLES: return r
        print("Unknown role. Type 'list' to see roles.")

def prompt_color(role):
    while True:
        c = input(f"Enter new color for '{role}' (or 'colors' to list): ").strip()
        if c == "colors": list_colors(); continue
        if c in COLOR_NAMES: return c
        print("Unknown color name. Try again or type 'colors'.")

def main():
    print("Sheldon Color Editor")
    list_current()
    changes = {}
    while True:
        role = prompt_role()
        if role is None: break
        color = prompt_color(role)
        changes[role] = color
        print(f" Staged: {role} -> {color}")
    if changes:
        set_colors(changes); save_overrides(changes)
        print("Saved new colors to styles/colors_settings.json")
    else:
        print("No changes made.")

if __name__ == "__main__":
    main()
