import sys


def main():
    # TODO: Uncomment the code below to pass the first stage
    while True:
        command = input("$ ")
        if command.strip() == "exit": break
        print(f"{command}: command not found") 
    pass

if __name__ == "__main__":
    main()
