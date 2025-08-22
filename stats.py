def get_num_words(text):
        words = text.split()
        num_words =len(words)
        return num_words

def get_characters(book_text):
	char_count= {}
	for character in book_text:
		lowercase_char = character.lower() # only gets the lower case characters
		if lowercase_char in char_count: #Your if statement handles when the character already exists:
			char_count[lowercase_char] += 1
		else:			    #And your else statement handles when it's the first time you see the character:
			char_count[lowercase_char] = 1

	return char_count
def sort_on(items):
	return items["num"]

def sort_characters(letters):
	new_list = []
	for char, num in letters.items():
		char_data = {} #creates a new empty dictionary for each character
		char_data["char"] = char # Add the character
		char_data["num"] = num #Add the count
		new_list.append(char_data)
	new_list.sort(reverse = True, key = sort_on)
	return new_list
