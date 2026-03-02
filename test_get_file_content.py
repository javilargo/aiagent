from functions.get_file_content import get_file_content

print("Result for lorem.txt")
get_file_content("calculator", "lorem.txt")

print("Result for current directory main.py:")
print(get_file_content("calculator", "main.py"))
print("Result for 'pkg' directory calculator.py:")
print(get_file_content("calculator", "pkg/calculator.py"))
print("Result for '/bin' directory 'cat':")
print(get_file_content("calculator", "/bin/cat"))
print("Result for 'pkg' directory 'does_not_exist.py':")
print(get_file_content("calculator", "pkg/does_not_exist.py"))
