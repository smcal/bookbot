
import sys
from stats import get_num_words
from stats import get_num_chars
from stats import ConvertDictToList
from stats import sort_on

def get_book_text(bookPath):
    with open(bookPath) as f:
        return f.read()
    
def print_report(text):
    listOfDict = ConvertDictToList(get_num_chars(text))
    listOfDict.sort(reverse=True, key=sort_on)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {get_num_words(text)} total words")
    print("--------- Character Count -------")
    
    for item in listOfDict:
        if item["name"].isalpha():
            print(f"{item["name"]}: {item["num"]}")
    
    print("============= END ===============")

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    

    bookPath = sys.argv[1]
    text = get_book_text(bookPath)
    print_report(text)

main()