s = "programming"
duplicates = set()

for ch in s:
    if s.count(ch) > 1:
        duplicates.add(ch)