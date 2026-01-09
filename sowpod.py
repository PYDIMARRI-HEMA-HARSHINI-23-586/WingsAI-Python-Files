import itertools

words = ["listen", "silent", "enlist", "rat", "tar", "art", "evil", "vile", "live", "veil"]

clusters = sorted(words, key=sorted)
anagram_groups = [list(g) for k, g in itertools.groupby(clusters, key=sorted)]

print(anagram_groups)
