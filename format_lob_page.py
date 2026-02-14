data = []
while True:
    more_data = input("Enter a string (multiple lines accepted, type 'done' to finish): ")
    if more_data == "done":
        break
    data.append(more_data)  # Add the input string to the list

data = '\n'.join(data)  # Join the list into a single string with newlines

lines: list[str] = []
line = ""
current_word = ""
for i in data:
    if i.lower() not in "abcdefghijklmnopqrstuvwxyz,. \n":
        continue

    if i == "\n":
        if current_word:
            line += f" {current_word}"
            current_word = ""
        lines.append(line)
        line = ""
        continue

    elif i == " ":
        if current_word:
            line += f" {current_word}"
            current_word = ""
    else:
        current_word += i

    if len(line) + len(current_word) + 1 == 80:
        lines.append(line)
        line = ""

if line or current_word:
    if current_word:
        line += f" {current_word}"
    lines.append(line)

# Fill the rest of each line with spaces if it's shorter than 40 characters
lines = [line.strip().ljust(80) for line in lines]

# Print each line
for line in lines:
    print(line)
try:
    import pyclip
    pyclip.copy(''.join(lines))
except ImportError:
    print("pyclip module not found. Install it with 'pip install pyclip' to enable clipboard functionality.")