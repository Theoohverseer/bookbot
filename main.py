import sys
from stats import get_num_words, get_characters
from stats import sort_characters

def get_book_text(filepath):
	with open(filepath) as f:
		book = f.read()
		return book
	#function code here
 	# write the code that opens and reads the file
        # return the contents	


def main():
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	book_path = sys.argv[1]
	book_text = get_book_text(book_path)







	#call get_book_text and print the results
	count = get_num_words(book_text)
	char_count = get_characters(book_text)
	sorted_chars = sort_characters(char_count)

	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}...")
	print("----------- Word Count ----------")
	print(f"Found {count} total words")
	print("--------- Character Count -------")

	for item in sorted_chars:
		character = item["char"]
		if character.isalpha():
			num_count = item["num"]
			print(f"{character}: {num_count}")
	print("============= END ===============")

main() #This actually runs the program
