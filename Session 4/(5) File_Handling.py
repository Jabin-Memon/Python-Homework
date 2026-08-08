# Assignment: File Handling and Exception Handling

print("*" * 10, "File Handling", "*" * 10)

text = input("Enter some text: ")

try:
    if text.strip() == "":
        raise ValueError("Empty Input")

    
    file = open("text.txt", "w")
    file.write(text)
    file.close()

    
    file = open("text.txt", "r")
    content = file.read()
    file.close()

    
    words = len(content.split())

    
    sentences = 0
    for i in content:
        if i in ".!?":
            sentences += 1

    
    file = open("text.txt", "a")
    file.write("\n\nNumber of Words: " + str(words))
    file.write("\nNumber of Sentences: " + str(sentences))
    file.close()

    print("Number of Words:", words)
    print("Number of Sentences:", sentences)
    print("Data appended successfully.")

except ValueError as e:
    print(e)