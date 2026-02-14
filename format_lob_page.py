# Allow multiple lines of input until the user types "done"
data = []
while True:
    more_data = input("Enter a string (multiple lines accepted, type 'done' to finish): ")
    if more_data == "done":
        break
    data.append(more_data)  # Add the input string to the list

data = '\n'.join(data)  # Join the list into a single string with newlines

# Go through the string character by character and build lines of text with a maximum width of 80 characters
lines: list[str] = []
line = ""
current_word = ""
for i in data:
    # Verify that the character will fit in the Library of Babel's character set
    if i.lower() not in "abcdefghijklmnopqrstuvwxyz,. \n":
        continue
    
    # If there is a new line, we append the current word, append the line, and start a new line
    if i == "\n":
        if current_word:
            line += f" {current_word}"
            current_word = ""
        lines.append(line)
        line = ""
        continue
    
    # If there is a space, we append the current word to the line and start a new word
    elif i == " ":
        if current_word:
            line += f" {current_word}"
            current_word = ""
    
    # Otherwise, we add the character to the current word
    else:
        current_word += i.lower()

    # If the line is exactly 80 characters long, we append it to the list of lines and start a new line
    # The current word will not be added to this line, but it will be added to the next line
    if len(line) + len(current_word) + 1 == 80:
        lines.append(line)
        line = ""

if line or current_word:
    if current_word:
        line += f" {current_word}"
    lines.append(line)

# Fill the rest of each line with spaces if it's shorter than 80 characters
lines = [line.strip().ljust(80) for line in lines]

# Print each line
for line in lines:
    print(line)
try:
    import pyclip
    pyclip.copy(''.join(lines))
except ImportError:
    print("pyclip module not found. Install it with 'pip install pyclip' to enable clipboard functionality.")