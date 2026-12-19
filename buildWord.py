# from wordfreq import iter_wordlist

# total = 0
# l = []

# for word in iter_wordlist("en", wordlist="best"):
# 	if word.isalpha() == True and len(word) == 5 and word.isascii():
# 		total += 1
# 		l.append(word)

# print(f"{total} words were found")
# pos = 0
# with open("Words.txt", "w") as f:

# 	for word in l:		
# 		if pos < 2014:
# 			f.write(word)
# 			f.write("\n")
# 			pos += 1

# 		else:
# 			break

import random
word_num = random.randint(1, 2014)
current_line = 1


with open("words.txt", "r") as file:
	lines = file.readlines()

	for line in lines:
		current_line +=1

		if current_line == word_num:
			secret = line
			print(secret)       