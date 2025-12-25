import sys

from stats import (
    get_sorted_stats,
    get_stats,
    get_word_count,
)


def main():
    check_sys_argv()
    rel_file_path = sys.argv[1]
    content = get_book_text(rel_file_path)
    num_words = get_word_count(content)
    stats = get_stats(content)
    # print(stats)
    sorted_stats = get_sorted_stats(stats)
    print_report(rel_file_path, num_words, sorted_stats)


def check_sys_argv():
    if len(sys.argv) != 2:
        print(f"Usage: python3 main.py <path_to_book>")
        sys.exit(1)


def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()


def print_report(book_path, num_words, sorted_stats):
    print("")
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for dict in sorted_stats:
        if not dict["char"].isalpha():
            continue
        else:
            print(f"{dict['char']}: {dict['num']}")
    print("============= END ===============")
    print("")


main()
