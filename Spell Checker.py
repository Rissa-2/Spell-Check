# Spell Checker
#wordlist = open("wordlist.txt")

word = input("Enter a word to check: ").lower()

# loops through all lines in file
with open("wordlist.txt") as wordlist:
  for x in wordlist:
    # Checks if the word is spelled correctly
    if(word == x.lower()):
      print("Correct spelling!")
      break

  else:
    print("Incorrect spelling.")


def 