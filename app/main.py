import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    while True:
        command = input("$ ")
        if command.strip() == "exit": break
        if command[:len("echo ")] != "echo ":
            print(f"{command}: command not found") 
        else: print(command[len("echo "):])
    pass

if __name__ == "__main__":
    main()
