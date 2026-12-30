
with open("story.txt", "r") as f:
    data = f.read()

    words = data.split()
    lines = data.splitlines()
    characters = len(data)

    print("Total words:", len(words))
    print("Total lines:", len(lines))
    print("Total characters:", characters)
