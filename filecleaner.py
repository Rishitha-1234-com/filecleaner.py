error_count = 0

with open("logs.txt", "r") as file, open("errors.txt", "w") as error_file:
    for line in file:
        if "ERROR" in line:
            error_file.write(line)
            error_count += 1

print(f"Total Errors Found: {error_count}")
