def count_r_letter(word: str) -> int:
    lower_word = word.lower()
    return lower_word.count("r")


if __name__ == "__main__":
    test_word = input('type the word below\n')
    cnt = count_r_letter(test_word)
    print(f"total r-count {cnt}")
