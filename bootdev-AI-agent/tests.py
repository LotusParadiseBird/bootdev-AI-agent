from functions.run_python_file import run_python_file

def main():
    #print(get_file_content("calculator", "lorem.txt"))
    
    print("Result for main.py(should print calc instructions):")
    print(run_python_file("calculator", "main.py"))

    print("Result for 'main.py' with 3+5(should run the calculator w/ nasty rendered result):")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("Result for 'tests.py' (should timeout):")
    print(run_python_file("calculator", "tests.py"))

    print("Result for '../main.py'(should return an error):")
    print(run_python_file("calculator", "../main.py"))
    
    print("Result for 'nonexistent.py'(should return a error):")
    print(run_python_file("calculator", "nonexistent.py"))


main()