from difflib import SequenceMatcher


def normalize(text):
    text = text.lower()

    for symbol in ".,!?;:":
        text = text.replace(symbol," ")

    words = text.split()

    return words




def similarity(word1,word2):
    a = set(word1)
    b = set(word2)

    common = len(a & b)
    unique = len(a | b)

    if unique == 0:
        return 0
    
    return (common/unique) * 100





def generate_ngrams(words,k):
    ngrams = []

    for i in range(len(words) - k + 1):
        group = words[i:i+k]
        phrase = " ".join(group)
        ngrams.append(phrase)

    return ngrams

def compare_assignments(assignments):

    names = []

    for name in assignments:
        if len(assignments[name]) >= 10:
            names.append(name)

    results = []

    for i in range(len(names)):
        for j in range(i + 1, len(names)):

            name1 = names[i]
            name2 = names[j]

            words1 = assignments[name1]
            words2 = assignments[name2]

            ngrams1 = generate_ngrams(words1, 3)
            ngrams2 = generate_ngrams(words2, 3)

            word_score = similarity(words1, words2)
            phrase_score = similarity(ngrams1, ngrams2)

            results.append((phrase_score, word_score, name1, name2))

    results.sort(reverse=True)

    return results


def highlight_matches(words1, words2):

    matcher = SequenceMatcher(None, words1, words2, autojunk=False)

    matched1 = set()
    matched2 = set()

    for i, j, size in matcher.get_matching_blocks():

        if size >= 5:
            for k in range(size):
                matched1.add(i + k)
                matched2.add(j + k)

    text1 = []
    text2 = []

    for i in range(len(words1)):
        text1.append((words1[i], i in matched1))

    for j in range(len(words2)):
        text2.append((words2[j], j in matched2))

    return text1, text2





