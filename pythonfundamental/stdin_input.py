import sys

for line in sys.stdin:
    if line.rstrip() == "q":
        break
        
    print(f"Input: {line.rstrip()}")
print("Exit!")


# readlines()

line = sys.stdin.readline()
print("Output: ", line.strip())

# readlines()

lines = sys.stdin.readlines()
print("Output lines: ", lines)
