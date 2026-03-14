from functions.write_file import write_file

def test():
    working_dir = ["calculator", "calculator", "calculator", "calculator"]
    file_path = ["lorem.txt", "pkg/morelorem.txt", "/tmp/temp.txt", "pkg/temp/temp2.txt"]
    content = ["wait, this isn't lorem ipsum", "lorem ipsum dolor sit amet", "this should not be allowed", "Yo ho ho"]

    # working_dir = ["calculator"]
    # file_path = ["lorem.txt"]

    for w, f, c in zip(working_dir, file_path, content):
        print(f"Result for {f}:")
        print(write_file(w, f, c))
        print("")

if __name__ == "__main__":
    test()