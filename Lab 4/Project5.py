import string

class WordFrequencyAnalyzer:
    def __init__(self, text):
        self.text = text
        self.words = self._clean_words(text)
        self.frequency = self._count_frequencies(self.words)

    def _clean_words(self, text):
        cleaned = []
        for raw_word in text.lower().split():
            word = raw_word.strip(string.punctuation)
            if word:
                cleaned.append(word)
        return cleaned

    def _count_frequencies(self, words):
        freq = {}
        for word in words:
            if word in freq:
                freq[word] += 1
            else:
                freq[word] = 1
        return freq

    # Number of words
    def total_words(self):
        return len(self.words)

    # Number of unique words
    def unique_words_count(self):
        return len(set(self.words))

    # Frequency of each word
    def display_frequencies(self):
        for word, count in self.frequency.items():
            print(f"{word}: {count}")

    # Most frequently occurring word
    def most_frequent_word(self):
        if not self.frequency:
            return None
        best_word = None
        best_count = 0
        for word, count in self.frequency.items():
            if count > best_count:
                best_count = count
                best_word = word
        return best_word, best_count

    # Least frequently occurring word
    def least_frequent_word(self):
        if not self.frequency:
            return None
        worst_word = None
        worst_count = None
        for word, count in self.frequency.items():
            if worst_count is None or count < worst_count:
                worst_count = count
                worst_word = word
        return worst_word, worst_count

    # Words occurring more than five times
    def words_more_than_five(self):
        result = []
        for word, count in self.frequency.items():
            if count > 5:
                result.append(word)
        return result

    # Whether a particular word occurs in the text
    def contains_word(self, target_word):
        return target_word.lower() in self.frequency


sample_text = "Python is easy. Python is powerful. Python is popular."
analyzer = WordFrequencyAnalyzer(sample_text)

print("Total words:", analyzer.total_words())
print("Unique words:", analyzer.unique_words_count())
analyzer.display_frequencies()
print("Most frequent:", analyzer.most_frequent_word())
print("Least frequent:", analyzer.least_frequent_word())
print("More than 5 times:", analyzer.words_more_than_five())
print("Contains 'python':", analyzer.contains_word("python"))