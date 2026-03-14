from functions.run_python_file import run_python_file

def test():
    working_dir = ["calculator", "calculator", "calculator", "calculator", "calculator", "calculator"]
    file_path = ["main.py", "main.py", "tests.py", "../main.py", "nonexistent.py", "lorem.txt"]
    args_list = [None, "3+5", None, None, None, None]

    # working_dir = ["calculator"]
    # file_path = ["lorem.txt"]

    for w, f, a in zip(working_dir, file_path, args_list):
        print(f"Result for {f}:")
        print(run_python_file(w, f, a))
        print("")

if __name__ == "__main__":
    test()