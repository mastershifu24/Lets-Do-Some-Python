# Your boss wants to know: 
# what word do customers say the most in their reviews?
# If two words tie, go with whichever one showed up first.

def most_frequent_word(sentence):
    counts = {}
    best_count = 0
    best_word = None
    for word in sentence.split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

        if counts[word] > best_count:
            best_count = counts[word]
            best_word = word
    return best_word

# Customer review: "great product fast delivery great packaging great service"
print(most_frequent_word("great product fast delivery great packaging great service"))
# Boss wants to know the buzz word -> "great" (shows up 3 times)

print(most_frequent_word("fast delivery fast product delivery"))
# Tie between "fast" and "delivery" -> return "fast" (came first)
