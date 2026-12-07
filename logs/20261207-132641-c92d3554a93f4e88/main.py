def uses_only(word: str, available: str) -> bool:
   avail_set = set(available.lower())
   return all(ch in avail_set for ch in word.lower())

def uses_all(word: str, required: str) -> bool:
   word_set = set(word.lower())
   return all(ch in word_set for ch in required.lower())

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))