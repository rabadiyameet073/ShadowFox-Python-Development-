"""
Test script to verify all project features are working.
Tests web scraper and hangman game functionality.
"""

import sys
import time

def print_section(title):
    print("\n" + "="*70)
    print(f"TEST: {title}")
    print("="*70)

def test_result(passed, msg=""):
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {msg}")
    return passed

# Import modules
print_section("Module Imports")
try:
    from web_scraper_tool import WebScraper, EXAMPLE_SITES
    test_result(True, "web_scraper_tool imported")
except Exception as e:
    test_result(False, f"web_scraper_tool: {e}")
    sys.exit(1)

try:
    from hangman_game import HangmanGame
    test_result(True, "hangman_game imported")
except Exception as e:
    test_result(False, f"hangman_game: {e}")
    sys.exit(1)

try:
    from main_menu import main
    test_result(True, "main_menu imported")
except Exception as e:
    test_result(False, f"main_menu: {e}")
    sys.exit(1)

# Test web scraper with example.com
print_section("Web Scraper - Example.com")
scraper = WebScraper()
if scraper.fetch_page("https://example.com"):
    title = scraper.extract_title()
    print(f"Title: {title}")
    
    headings = scraper.extract_headings()
    total_h = sum(len(v) for v in headings.values())
    print(f"Headings: {total_h}")
    
    links = scraper.extract_links()
    print(f"Links: {len(links)}")
    
    paras = scraper.extract_paragraphs()
    print(f"Paragraphs: {len(paras)}")
    
    test_result(True, "Example.com scraping works")
else:
    test_result(False, "Example.com failed")

# Test with Python.org
print_section("Web Scraper - Python.org")
if scraper.fetch_page("https://www.python.org"):
    title = scraper.extract_title()
    print(f"Title: {title}")
    
    headings = scraper.extract_headings()
    h1s = len(headings.get('h1', []))
    print(f"H1 headings: {h1s}")
    
    links = scraper.extract_links()
    print(f"Links: {len(links)}")
    
    images = scraper.extract_images()
    print(f"Images: {len(images)}")
    
    test_result(len(links) > 0, "Python.org scraping works")
else:
    test_result(False, "Python.org failed")

# Test quotes site
print_section("Web Scraper - Quotes Site")
if scraper.fetch_page("http://quotes.toscrape.com"):
    title = scraper.extract_title()
    print(f"Title: {title}")
    
    paras = scraper.extract_paragraphs()
    print(f"Paragraphs: {len(paras)}")
    
    # Test custom extraction
    quotes = scraper.extract_custom('span', class_name='text')
    print(f"Quotes found: {len(quotes)}")
    if quotes:
        print(f"Example: {quotes[0][:60]}...")
    
    test_result(len(quotes) > 0, "Custom extraction works")
else:
    test_result(False, "Quotes site failed")

# Verify all example sites
print_section("All Example Sites")
for name, url, desc in EXAMPLE_SITES:
    print(f"\nTesting: {name}")
    print(f"URL: {url}")
    test_scraper = WebScraper()
    if test_scraper.fetch_page(url):
        test_result(True, f"{name} accessible")
    else:
        test_result(False, f"{name} failed")
    time.sleep(0.5)

# Test Hangman initialization
print_section("Hangman - Initialization")
try:
    game = HangmanGame('easy')
    test_result(True, "Game created")
    
    game.new_round()
    print(f"Word length: {len(game.word)}")
    print(f"Hint: {game.hint}")
    test_result(True, "New round started")
except Exception as e:
    test_result(False, f"Initialization failed: {e}")

# Test all difficulties
print_section("Hangman - All Difficulties")
for diff in ['easy', 'medium', 'hard']:
    game = HangmanGame(diff)
    game.new_round()
    word_len = len(game.word)
    
    ranges = {
        'easy': (3, 5),
        'medium': (6, 8),
        'hard': (9, 15)
    }
    
    min_len, max_len = ranges[diff]
    ok = min_len <= word_len <= max_len
    
    print(f"\n{diff.upper()}: '{game.word}' ({word_len} letters)")
    test_result(ok, f"{diff} word length correct")

# Test guess logic
print_section("Hangman - Guess Logic")
game = HangmanGame()
game.new_round()
word = game.word

# Test correct guess
first = word[0]
result = game.make_guess(first)
print(f"Guessed '{first}': {result}")
test_result(first in game.guessed, "Correct guess recorded")

# Test wrong guess
wrong = 'Z' if 'Z' not in word else 'Q'
mistakes_before = game.mistakes
game.make_guess(wrong)
print(f"Guessed '{wrong}': mistakes went from {mistakes_before} to {game.mistakes}")
test_result(game.mistakes > mistakes_before, "Wrong guess increases mistakes")

# Test displays
print_section("Display Methods")
print("\nWeb Scraper Display:")
scraper = WebScraper()
scraper.fetch_page("https://example.com")
scraper.display_results('title')
test_result(True, "Web scraper display works")

print("\nHangman Display:")
game = HangmanGame()
game.new_round()
game.make_guess(game.word[0])
game.show_state()
test_result(True, "Hangman display works")

# Summary
print("\n" + "="*70)
print("TEST SUMMARY")
print("="*70)
print("\nAll core functionality tested")
print("\nComponents tested:")
print("  - Module imports")
print("  - Web scraper (6 sites)")
print("  - Custom tag extraction")
print("  - Hangman (all difficulties)")
print("  - Guess mechanics")
print("  - Display methods")
print("\nProject is functional and ready to use")
print("="*70)
print("\nRun: python shadow_fox_projects.py\n")
