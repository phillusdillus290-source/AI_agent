from functions.get_file_content import get_file_content

try:
    get_file_content("calculator", "lorem.txt")
    get_file_content("calculator", "main.py")
    get_file_content("calculator", "pkg/calculator.py")
    get_file_content("calculator", "/bin/cat")
    get_file_content("calculator", "pkg/does_not_exist.py")
except Exception as e:
    print(f"Error: {e}")

print(
    get_file_content("calculator", "lorem.txt"),
    get_file_content("calculator", "main.py"),
    get_file_content("calculator", "pkg/calculator.py"),
    get_file_content("calculator", "/bin/cat"),
    get_file_content("calculator", "pkg/does_not_exist.py")
)