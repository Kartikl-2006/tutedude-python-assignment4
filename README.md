# Task 1: Read a File and Handle Errors

def read_file(filename):
    try:
        with open(filename, "r") as file:
            print("Reading file content:")
            for idx, line in enumerate(file, start=1):
                print(f"Line {idx}: {line.strip()}")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")

if __name__ == "__main__":
    read_file("sample.txt")
# Task 2: Write and Append Data to a File

def write_to_file(filename, text):
    with open(filename, "w") as file:
        file.write(text + "\n")
    print(f"Data successfully written to {filename}.")

def append_to_file(filename, text):
    with open(filename, "a") as file:
        file.write(text + "\n")
    print("Data successfully appended.")

def read_file(filename):
    print(f"\nFinal content of {filename}:")
    with open(filename, "r") as file:
        for line in file:
            print(line.strip())

if __name__ == "__main__":
    filename = "output.txt"

    # Write data
    text1 = input("Enter text to write to the file: ")
    write_to_file(filename, text1)

    # Append data
    text2 = input("Enter additional text to append: ")
    append_to_file(filename, text2)

    # Read final content
    read_file(filename)