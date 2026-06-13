from collections import Counter

def universal_strings(words1, words2):
    """Find universal strings from words1"""
    result = []
    word2_chars = Counter()
    
    for word in words2:
        for char in word:
            word2_chars[char] = max(word2_chars[char], word.count(char))
    
    for word in words1:
        word_chars = Counter(word)
        if all(word_chars[char] >= count for char, count in word2_chars.items()):
            result.append(word)
    
    return result

print("Universal Strings")
print()

print("Test 1:")
words1_1 = ["amazon", "apple", "facebook", "google", "leetcode"]
words2_1 = ["e", "o"]
result1 = universal_strings(words1_1, words2_1)
print(f"words1 = {words1_1}")
print(f"words2 = {words2_1}")
print(f"Output: {result1}")
print()

print("Test 2:")
words1_2 = ["amazon", "apple", "facebook", "google", "leetcode"]
words2_2 = ["l", "e"]
result2 = universal_strings(words1_2, words2_2)
print(f"words1 = {words1_2}")
print(f"words2 = {words2_2}")
print(f"Output: {result2}")
