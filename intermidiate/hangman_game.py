"""
Simple hangman word guessing game with different difficulty levels.
"""

import random
from typing import Tuple


class HangmanGame:
    # Word lists for each difficulty
    WORDS = {
        'easy': [
            ('CAT', 'Meows'), ('DOG', 'Barks'), ('SUN', 'Star'), 
            ('BOOK', 'Read it'), ('RAIN', 'Water from sky')
        ],
        'medium': [
            ('PYTHON', 'Coding language'), ('GUITAR', 'Strings'), 
            ('MOUNTAIN', 'High place'), ('BICYCLE', 'Two wheels')
        ],
        'hard': [
            ('ALGORITHM', 'Steps to solve'), ('CRYPTOGRAPHY', 'Secrets'), 
            ('SEMICONDUCTOR', 'Electronics'), ('PSYCHOLOGY', 'Mind study')
        ]
    }
    
    # Drawing stages
    STAGES = [
        """
           -----
           |   |
               |
               |
               |
               |
           -----
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
           -----
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
           -----
        """,
        """
           -----
           |   |
           O   |
          \\|   |
               |
               |
           -----
        """,
        """
           -----
           |   |
           O   |
          \\|/  |
               |
               |
           -----
        """,
        """
           -----
           |   |
           O   |
          \\|/  |
           |   |
               |
           -----
        """,
        """
           -----
           |   |
           O   |
          \\|/  |
           |   |
          /    |
           -----
        """,
        """
           -----
           |   |
           O   |
          \\|/  |
           |   |
          / \\  |
           -----
        GAME OVER
        """
    ]
    
    def __init__(self, difficulty='medium'):
        self.difficulty = difficulty
        self.word = ''
        self.hint = ''
        self.guessed = set()
        self.max_mistakes = 7
        self.mistakes = 0
        self.score = 0
    
    def new_round(self):
        words = self.WORDS.get(self.difficulty, self.WORDS['medium'])
        self.word, self.hint = random.choice(words)
        self.guessed = set()
        self.mistakes = 0
    
    def get_display(self):
        return ' '.join([letter if letter in self.guessed else '_' for letter in self.word])
    
    def show_state(self):
        print("\n" + "="*60)
        
        if self.mistakes < len(self.STAGES):
            print(self.STAGES[self.mistakes])
        
        print("="*60)
        print(f"Word:     {self.get_display()}")
        print(f"Mistakes: {self.mistakes}/{self.max_mistakes}")
        
        if self.guessed:
            correct = [l for l in sorted(self.guessed) if l in self.word]
            wrong = [l for l in sorted(self.guessed) if l not in self.word]
            
            if correct:
                print(f"Correct:  {', '.join(correct)}")
            if wrong:
                print(f"Wrong:    {', '.join(wrong)}")
        else:
            print("Guessed:  (none)")
        
        print(f"Hint:     {self.hint}")
        print("="*60)
    
    def get_hint(self, level):
        if level == 1:
            print(f"> Word is {len(self.word)} letters long")
        elif level == 2:
            print(f"> Starts with '{self.word[0]}'")
        elif level == 3:
            vowels = set(l for l in self.word if l in 'AEIOU')
            print(f"> Vowels: {', '.join(vowels)}")
    
    def make_guess(self, char) -> str:
        char = char.upper()
        
        if not char.isalpha() or len(char) != 1:
            return "[!] Enter a single letter"
        
        if char in self.guessed:
            return "[!] Already guessed that"
        
        self.guessed.add(char)
        
        if char in self.word:
            return f"[+] Yes! '{char}' is in the word"
        
        self.mistakes += 1
        return f"[-] Nope, '{char}' is not in the word"
    
    def won(self):
        return all(letter in self.guessed for letter in self.word)
    
    def over(self):
        return self.won() or self.mistakes >= self.max_mistakes

    def play(self):
        self.new_round()
        print("\n" + "="*60)
        print("HANGMAN - START")
        print("="*60)
        print(f"\nDifficulty: {self.difficulty.upper()}")
        print(f"Word length: {len(self.word)} letters")
        print(f"Hint: {self.hint}")
        
        hints_used = 0
        
        while not self.over():
            self.show_state()
            print("\n" + "-"*60)
            print("OPTIONS:")
            print("-"*60)
            print("1. Guess letter")
            print("2. Get hint (max 3)")
            print("3. Solve word")
            print("-"*60)
            choice = input("Select: ").strip()
            
            if choice == '1':
                msg = self.make_guess(input("Letter: ").strip())
                print(msg)
            
            elif choice == '2':
                if hints_used < 3:
                    hints_used += 1
                    self.get_hint(hints_used)
                else:
                    print("[!] No hints left")
            
            elif choice == '3':
                answer = input("Enter word: ").strip().upper()
                if answer == self.word:
                    self.guessed.update(list(self.word))
                    print("[+] Correct!")
                else:
                    self.mistakes += 1
                    print("[-] Wrong word")
            else:
                print("[!] Invalid option")
        
        # Show final result
        self.show_state()
        print("\n" + "="*60)
        
        if self.won():
            points = 100 * {'easy':1, 'medium':2, 'hard':3}[self.difficulty]
            points -= self.mistakes * 10
            self.score += max(points, 0)
            
            print("YOU WON!")
            print("="*60)
            print(f"\nThe word was: {self.word}")
            print(f"Points: {points}")
            print(f"Total score: {self.score}")
            print(f"Mistakes: {self.mistakes}/{self.max_mistakes}")
        else:
            print("GAME OVER")
            print("="*60)
            print(f"\nRan out of chances!")
            print(f"The word was: {self.word}")
        
        print("="*60)


def run_hangman_game():
    print("\n" + "="*60)
    print("HANGMAN GAME")
    print("="*60)
    print("\nGuess the word letter by letter before you run out of tries")
    
    game = HangmanGame()
    
    while True:
        print("\n" + "-"*60)
        print("SELECT DIFFICULTY:")
        print("-"*60)
        print("1. Easy    (4-5 letters, 100pts base)")
        print("2. Medium  (6-8 letters, 200pts base)")
        print("3. Hard    (9-14 letters, 300pts base)")
        print("4. Back to main menu")
        print("-"*60)
        
        choice = input("Select: ").strip()
        
        if choice in ['1','2','3']:
            game.difficulty = {'1':'easy', '2':'medium', '3':'hard'}[choice]
            game.play()
        elif choice == '4':
            break
        else:
            print("[!] Invalid choice")


if __name__ == "__main__":
    print("Hangman Game")
    print("="*50)
    run_hangman_game()
