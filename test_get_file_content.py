from functions.get_file_content import get_file_content
from config import MAX_CHARS


print("Result for lorem.txt:")
r1 = get_file_content("calculator", "lorem.txt")
print(f'Char count: {len(r1)}, Contains truncation message: {f"truncated at {MAX_CHARS} characters" in r1}')
print("Result for main.py:")
r2 = get_file_content("calculator", "main.py")
print(r2)
print("Result for pkg/calculator.py:")
r3 = get_file_content("calculator", "pkg/calculator.py")
print(r3)
print("Result for /bin/cat")
r4 = get_file_content("calculator", "/bin/cat")
print(r4)
print("Result for lorem.txt:")
r5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(r5)