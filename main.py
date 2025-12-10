import sys
from stats import get_num_words, get_char_counts, sorted_char_counts

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
        return file_contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    contents = get_book_text(path)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f'Found {get_num_words(contents)} total words')
    print("--------- Character Count -------")

    word_count = get_char_counts(contents)
    sorted_counts = sorted_char_counts(word_count)
    
    for count in sorted_counts:
        if count["char"].isalpha():
            print(f'{count["char"]}: {count["num"]}')
    print("============= END ===============")

if __name__ == "__main__":
    main()
