from functions.get_files_info import get_files_info

def test():
    working_dir = ["calculator", "calculator", "calculator", "calculator", "calculator"]
    rel_dir = [".", "pkg", "/bin", "../", "rysi"]

    for w, r in zip(working_dir, rel_dir):
        print(f"Result for {r}:")
        print(get_files_info(w, r))
        print("")

if __name__ == "__main__":
    test()