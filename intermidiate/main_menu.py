"""
Main menu for the Shadow Fox projects.
"""

import sys

try:
    from web_scraper_tool import run_web_scraper
    from hangman_game import run_hangman_game
except ImportError as err:
    print(f"[!] Import error: {err}")
    print("[!] Make sure all project files are in the same folder")
    sys.exit(1)


def show_banner():
    print("\n" + "=" * 60)
    print("SHADOW FOX INTERMEDIATE PROJECTS")
    print("=" * 60)
    print("\nTwo Python projects for learning:")
    print("- Web scraper for extracting site data")
    print("- Hangman word guessing game\n")


def show_menu():
    print("\n" + "-" * 40)
    print("MAIN MENU")
    print("-" * 40)
    print("1. Web Scraper")
    print("2. Hangman Game")
    print("3. Exit")
    print("-" * 40)


def main():
    show_banner()
    
    while True:
        show_menu()
        choice = input("Select: ").strip()
        
        if choice == '1':
            run_web_scraper()
            
        elif choice == '2':
            run_hangman_game()
            
        elif choice == '3':
            print("\n" + "=" * 60)
            print("Thanks for using these projects!")
            print("=" * 60 + "\n")
            break
            
        else:
            print("\n[!] Invalid choice. Enter 1, 2, or 3")


if __name__ == "__main__":
    main()
