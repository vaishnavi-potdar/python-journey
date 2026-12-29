
# PYTHON FILE I/O PRACTICE


# 1. WRITE MODE (w)
# Creates a file or overwrites existing content

with open("story.txt", "w") as f:
    f.write("Python is easy.\n")
    f.write("Python is powerful.\n")
    f.write("I love Python.\n")

print("File created and written successfully!")


# 2. READ MODE (r)
# Reads the complete content of the file

with open("story.txt", "r") as f:
    data = f.read()
    print("\nComplete file content:")
    print(data)


# 3. READLINE()
# Reads one line at a time

with open("story.txt", "r") as f:
    print("First line:")
    print(f.readline())

    print("Second line:")
    print(f.readline())


# 4. READLINES()
# Returns all lines in the form of a list

with open("story.txt", "r") as f:
    lines = f.readlines()
    print("All lines as a list:")
    print(lines)


# 5. FOR LOOP
# Reads and prints each line separately

with open("story.txt", "r") as f:
    print("\nPrinting line by line:")
    for line in f:
        print(line.strip())


# 6. APPEND MODE (a)
# Adds new content without deleting old content

with open("story.txt", "a") as f:
    f.write("File handling is interesting.\n")

print("\nContent appended successfully!")


# 7. COUNT WORDS
# Counts total words in a file

with open("story.txt", "r") as f:
    data = f.read()
    words = data.split()
    print("\nTotal words:", len(words))


# 8. COUNT LINES
# Counts total lines in a file

with open("story.txt", "r") as f:
    lines = f.readlines()
    print("Total lines:", len(lines))


# 9. COUNT CHARACTERS
# Counts all characters including spaces and newlines

with open("story.txt", "r") as f:
    data = f.read()
    print("Total characters:", len(data))


# 10. SEARCH A WORD
# Checks whether a word exists in a file

with open("story.txt", "r") as f:
    data = f.read()

    if "Python" in data:
        print("\nPython word found!")
    else:
        print("\nPython word not found!")


# 11. COUNT OCCURRENCES
# Counts how many times a word appears

with open("story.txt", "r") as f:
    data = f.read()
    count = data.count("Python")
    print("\nPython appears:", count, "times")


# 12. REPLACE A WORD
# Replaces a particular word throughout the file

with open("story.txt", "r") as f:
    data = f.read()

data = data.replace("Python", "Java")

with open("story.txt", "w") as f:
    f.write(data)

print("\nWord replaced successfully!")


# 13. UPPERCASE
# Converts all file content into uppercase

with open("story.txt", "r") as f:
    data = f.read()

with open("uppercase.txt", "w") as f:
    f.write(data.upper())


# 14. COPY FILE
# Copies content from one file to another

with open("story.txt", "r") as f:
    data = f.read()

with open("copy.txt", "w") as f:
    f.write(data)


# 15. LONGEST WORD
# Finds the longest word in the file

with open("story.txt", "r") as f:
    words = f.read().split()

longest = ""

for word in words:
    if len(word) > len(longest):
        longest = word

print("\nLongest word:", longest)


# 16. FREQUENCY OF WORDS
# Counts how many times each word occurs

with open("story.txt", "r") as f:
    words = f.read().split()

freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

print("\nWord frequency:")
print(freq)


# 17. REMOVE BLANK LINES
# Creates a new file without empty lines

with open("story.txt", "r") as f:
    lines = f.readlines()

with open("newstory.txt", "w") as f:
    for line in lines:
        if line.strip():
            f.write(line)


# 18. COUNT VOWELS
# Counts vowels in the complete file

with open("story.txt", "r") as f:
    data = f.read()

vowels = "aeiouAEIOU"
count = 0

for char in data:
    if char in vowels:
        count += 1

print("\nTotal vowels:", count)


# 19. TELL()
# Returns the current position of the file pointer

with open("story.txt", "r") as f:
    print("\nCurrent position:", f.tell())

    f.read(5)

    print("Position after reading 5 characters:", f.tell())


# 20. SEEK()
# Moves the file pointer to a particular position

with open("story.txt", "r") as f:
    f.read(10)

    print("\nPosition before seek:", f.tell())

    f.seek(0)

    print("Position after seek:", f.tell())

    print("Reading again:")
    print(f.read())


# 21. X MODE
# Creates a new file, but gives an error if it already exists

try:
    with open("newfile.txt", "x") as f:
        f.write("This is a newly created file.")

    print("\nNew file created!")

except FileExistsError:
    print("\nFile already exists!")


# ==========================================
#                 END
# ==========================================
