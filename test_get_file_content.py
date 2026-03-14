from functions.get_file_content import get_file_content

def test():
    working_dir = ["calculator", "calculator", "calculator", "calculator", "calculator"]
    file_path = ["lorem.txt", "main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]

    # working_dir = ["calculator"]
    # file_path = ["lorem.txt"]

    for w, f in zip(working_dir, file_path):
        print(f"Result for {f}:")
        print(get_file_content(w, f))
        print("")

if __name__ == "__main__":
    test()