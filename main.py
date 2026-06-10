string = input("ENTER YOUR OWN WORD: ")

char = input("ENTER YOUR OWN CHARACTER: ")

i = 0
count = 0

while (i < len(string)):
    if (string[i] == char):
        count = count + 1
    i = i + 1


print("THE NUMBER OF OCCURRENCES OF THE CHARACTER IN THE STRING IS: ", count)