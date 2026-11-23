# ============================================================
# PYTHON FILE HANDLING - LESSON 8
# FILE CURSOR: tell() AND seek()
# ============================================================


# ------------------------------------------------------------
# EXAMPLE 1: tell() - INITIAL CURSOR POSITION
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print(file.tell())


# Output:
# 0


# ------------------------------------------------------------
# EXAMPLE 2: tell() - CURSOR POSITION AFTER READING
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print(file.tell())

    content = file.read(6)
    print(content)

    print(file.tell())


# Output (assuming ASCII text "PythonProgramming"):
# 0
# Python
# 6


# ------------------------------------------------------------
# EXAMPLE 3: MULTIPLE READS AND CURSOR MOVEMENT
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print(file.read(6))
    print(file.tell())

    print(file.read(4))
    print(file.tell())

    print(file.read(3))
    print(file.tell())


# Output:
# Python
# 6
# Prog
# 10
# ram
# 13


# ------------------------------------------------------------
# EXAMPLE 4: seek() - MOVE CURSOR TO POSITION 6
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    file.seek(6)
    print(file.read())


# Output:
# Programming


# ------------------------------------------------------------
# EXAMPLE 5: seek(0) - RESET CURSOR TO BEGINNING
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    file.read(6)

    print(file.read())

    file.seek(0)

    print(file.read())


# Output:
# Programming
# PythonProgramming


# ------------------------------------------------------------
# EXAMPLE 6: seek() - MOVE TO POSITION 4 AND READ 3 CHARACTERS
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    file.seek(4)
    print(file.read(3))


# Output:
# onP


# ------------------------------------------------------------
# EXAMPLE 7: seek() WITH whence=0 (BEGINNING OF FILE)
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    file.seek(6, 0)
    print(file.read())


# Output:
# Programming


# ------------------------------------------------------------
# EXAMPLE 8: seek() WITH whence=1 (CURRENT POSITION)
# BINARY MODE - RELATIVE MOVEMENT
# ------------------------------------------------------------

with open("data.txt", "rb") as file:
    file.seek(4, 0)
    print(file.read(1))

    file.seek(2, 1)
    print(file.read(1))


# Output:
# b'E'
# b'H'


# ------------------------------------------------------------
# EXAMPLE 9: seek() WITH whence=2 (END OF FILE)
# MOVE 3 BYTES BACKWARD FROM END
# ------------------------------------------------------------

with open("data.txt", "rb") as file:
    file.seek(-3, 2)
    print(file.read())


# Output:
# b'HIJ'


# ------------------------------------------------------------
# EXAMPLE 10: tell() AND seek() TOGETHER
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print("Initial:", file.tell())

    print(file.read(4))
    print("After reading:", file.tell())

    file.seek(2)
    print("After seeking:", file.tell())

    print(file.read(3))
    print("Final:", file.tell())


# Output:
# Initial: 0
# ABCD
# After reading: 4
# After seeking: 2
# CDE
# Final: 5


# ------------------------------------------------------------
# EXAMPLE 11: READ A FILE AGAIN USING seek(0)
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    first_read = file.read()
    print(first_read)

    file.seek(0)

    second_read = file.read()
    print(second_read)


# Output:
# (The file content is printed twice)


# ------------------------------------------------------------
# EXAMPLE 12: SKIP THE BEGINNING OF A FILE
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    file.seek(7)
    print(file.read())


# Output:
# Programming


# ------------------------------------------------------------
# EXAMPLE 13: READ THE LAST 5 BYTES OF A FILE
# BINARY MODE
# ------------------------------------------------------------

with open("data.txt", "rb") as file:
    file.seek(-5, 2)
    last_bytes = file.read()

    print(last_bytes)


# Output:
# b'FGHIJ'


# ------------------------------------------------------------
# EXAMPLE 14: TRACK CURSOR POSITION WHILE READING LINES
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    while True:
        position = file.tell()
        line = file.readline()

        if not line:
            break

        print("Position:", position)
        print("Line:", line.strip())


# Sample Output (for a file containing):
# Python
# Java
# SQL
#
# Position: 0
# Line: Python
# Position: 7
# Line: Java
# Position: 12
# Line: SQL


# ------------------------------------------------------------
# EXAMPLE 15: FILE CURSOR WITH readline()
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print(file.tell())

    file.readline()
    print(file.tell())

    file.readline()
    print(file.tell())

    file.seek(0)
    print(file.tell())


# Sample Output (for a file containing):
# Python
# Java
# SQL
#
# 0
# 7
# 12
# 0


# ------------------------------------------------------------
# EXAMPLE 16: READING A FILE TWICE WITHOUT RESETTING CURSOR
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print(file.read())
    print(file.read())


# Output:
# (First print displays the entire file)
# (Second print displays an empty string)


# ------------------------------------------------------------
# EXAMPLE 17: READ 5 CHARACTERS IN BINARY MODE
# ------------------------------------------------------------

with open("data.txt", "rb") as file:
    content = file.read(5)
    print(content)
    print(file.tell())


# Output (if file starts with ABCDE):
# b'ABCDE'
# 5


# ------------------------------------------------------------
# EXAMPLE 18: CURSOR TRACKER - COMPLETE PRACTICE PROGRAM
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print("Initial position:", file.tell())

    print("First read:", file.read(3))
    print("Position:", file.tell())

    print("Second read:", file.read(2))
    print("Position:", file.tell())

    file.seek(0)
    print("After reset:", file.tell())

    print("Full content:", file.read())


# Output (assuming data.txt contains ABCDEFGHIJ):
# Initial position: 0
# First read: ABC
# Position: 3
# Second read: DE
# Position: 5
# After reset: 0
# Full content: ABCDEFGHIJ


# ------------------------------------------------------------
# EXAMPLE 19: CHECKING FILE CLOSED STATUS WITH CURSOR WORK
# ------------------------------------------------------------

with open("data.txt", "r") as file:
    print("Before reading:", file.tell())
    print(file.read(5))
    print("After reading:", file.tell())
    file.seek(0)
    print("After reset:", file.tell())

print("File closed:", file.closed)


# Output (assuming data.txt contains PythonProgramming):
# Before reading: 0
# Python
# After reading: 5
# After reset: 0
# File closed: True


# ------------------------------------------------------------
# EXAMPLE 20: READ LAST 4 BYTES
# BINARY MODE
# ------------------------------------------------------------

with open("data.txt", "rb") as file:
    file.seek(-4, 2)
    print(file.read())


# Output (assuming data.txt contains ABCDEFGHIJ):
# b'GHIJ'