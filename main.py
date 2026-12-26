from count_r import count_r_letter

def main():
    print("===== Tool for counting the number of r's in words =====")
    print("Enter 'q' to exit the program\n")
    while True:
        user_input = input("Please enter a word:").strip()
        if user_input.lower() == "q":
            print("Program exit")
            break
        if not user_input:
            print("Input cannot be empty!")
            continue
        res = count_r_letter(user_input)
        print(f"The number of r/R in {user_input}: {res}\n")


if __name__ == "__main__":
    main()
