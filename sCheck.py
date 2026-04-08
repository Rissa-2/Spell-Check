"""
spellCheck.py - Spell Checker Program
--------------------------------------
Validates words against a reference dictionary (wordlist.txt).
Suggests corrections for misspelled words using edit-distance logic.

Usage: python spellCheck.py
"""

import os
import sys


# ──────────────────────────────────────────────
# 1. Load the word list
# ──────────────────────────────────────────────

def load_wordlist(filepath: str) -> set[str]:
    """Load words from a file into a lowercase set."""
    if not os.path.exists(filepath):
        print(f"[ERROR] Word list file '{filepath}' not found.")
        print("        Place 'wordlist.txt' in the same directory as spellCheck.py and re-run.")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        words = {line.strip().lower() for line in f if line.strip()}

    print(f"[INFO]  Dictionary loaded — {len(words):,} words from '{filepath}'.\n")
    return words


# ──────────────────────────────────────────────
# 2. Edit-distance helpers
# ──────────────────────────────────────────────

def one_edit_away(word: str, candidate: str) -> bool:
    """
    Return True if `candidate` is exactly ONE edit away from `word`.
    The three allowed edits are:
      • Insertion   – add one letter to word  → candidate
      • Deletion    – remove one letter from word → candidate
      • Substitution – change one letter of word  → candidate
    """
    len_w = len(word)
    len_c = len(candidate)

    # Length difference > 1 can never be one edit away
    if abs(len_w - len_c) > 1:
        return False

    # ── Substitution (same length) ──────────────
    if len_w == len_c:
        diffs = sum(w != c for w, c in zip(word, candidate))
        return diffs == 1

    # ── Insertion / Deletion (lengths differ by 1) ──
    # Ensure word is the shorter string for a unified check
    shorter, longer = (word, candidate) if len_w < len_c else (candidate, word)
    i = j = 0
    found_diff = False
    while i < len(shorter) and j < len(longer):
        if shorter[i] != longer[j]:
            if found_diff:          # second mismatch → more than one edit
                return False
            found_diff = True
            j += 1                  # skip the extra character in the longer string
        else:
            i += 1
            j += 1
    return True                     # trailing extra char in longer counts as the one edit


def find_one_edit_suggestions(word: str, wordlist: set[str]) -> list[str]:
    """
    Scan the entire wordlist and collect every word that is exactly
    one edit away from `word`.  Returns a sorted list (alphabetical).
    """
    return sorted(w for w in wordlist if one_edit_away(word, w))


# ──────────────────────────────────────────────
# 3. Main program loop
# ──────────────────────────────────────────────

def main():
    print("=" * 55)
    print("         S P E L L   C H E C K E R")
    print("=" * 55)
    print("  Type a word to check its spelling.")
    print("  Enter  '111'  to exit.\n")

    # Locate wordlist.txt next to this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    wordlist_path = os.path.join(script_dir, "wordlist.txt")

    wordlist = load_wordlist(wordlist_path)

    while True:
        try:
            user_input = input("Enter a word: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting spell checker. Goodbye!")
            break

        # ── Exit condition ──────────────────────
        if user_input == "111":
            print("\nExiting spell checker. Goodbye!")
            break

        # ── Blank input ─────────────────────────
        if not user_input:
            print("  [!] No input detected. Please type a word.\n")
            continue

        # ── Non-alpha warning (still processed) ─
        clean = user_input.lower()
        if not clean.isalpha():
            print(f"  [!] '{user_input}' contains non-letter characters.")

        # ── Check spelling ──────────────────────
        if clean in wordlist:
            print(f"  ✔  '{user_input}' is spelled CORRECTLY.\n")
        else:
            suggestions = find_one_edit_suggestions(clean, wordlist)

            if suggestions:
                print(f"  ✘  '{user_input}' is NOT in the dictionary.")
                print(f"  →  One edit away — did you mean:")
                # Display up to 10 suggestions to keep output readable
                display = suggestions[:10]
                for s in display:
                    print(f"       • {s}")
                if len(suggestions) > 10:
                    print(f"       … and {len(suggestions) - 10} more suggestion(s).")
            else:
                print(f"  ✘  '{user_input}' is NOT in the dictionary.")
                print(f"  ✘  No words found within one edit. Check spelling carefully.")

            print()


if __name__ == "__main__":
    main()
