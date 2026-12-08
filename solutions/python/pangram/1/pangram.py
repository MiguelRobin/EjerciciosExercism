def is_pangram(sentence):
    if sentence == "":
        return False
    alfabeto = set("abcdefghijklmnopqrstuvwxyz")
    sentence = sentence.lower()
    return len(sorted(alfabeto - set(sentence))) == 0
