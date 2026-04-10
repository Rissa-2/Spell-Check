# Spell Checker
#wordlist = open("wordlist.txt")

def one_edit(word: str, candidate: str) -> bool:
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


def one_edit_suggestions(word: str, wordlist: set[str]) -> list[str]:
    return sorted(w for w in wordlist if one_edit(word, w))

def main():
    while True:
        word = input("Enter a word to check or type 111 to exit: ").lower()
        # Check for exit condition
        if word == "111":
            break
        
        # loops through all lines in file
        with open("wordlist.txt") as wordlist:
            word_set = set(line.lower().strip() for line in wordlist)
        # Checks if the word is spelled correctly
        if word in word_set:
            print("Correct spelling!")
        else:
            # Suggest corrections
              suggestions = one_edit_suggestions(word, word_set)
              if suggestions:
                  print("Did you mean one of these?")
                  for s in suggestions:
                      print(f" - {s}")
              else:
                  print("The word was not found.")
                  

if __name__ == "__main__":
    main()