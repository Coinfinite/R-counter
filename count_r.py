def count_r_letter(word: str) -> int:
    lower_word = word.lower()
    return lower_word.count("r")


if __name__ == "__main__":
    test_words = input('type the word below')
    for w in test_words:
        cnt = count_r_letter(w)
        print(f"total r-count {cnt}")
