"""
Main launcher for Shadow Fox intermediate projects.
Run this file to start the program.

Usage: python shadow_fox_projects.py
"""

import sys

try:
    from main_menu import main
except ImportError as err:
    print("[!] Could not import main_menu module")
    print(f"[!] Error: {err}")
    print("\n[!] Make sure these files are in the same folder:")
    print("    - shadow_fox_projects.py")
    print("    - main_menu.py")
    print("    - web_scraper_tool.py")
    print("    - hangman_game.py")
    sys.exit(1)


if __name__ == "__main__":
    main()
