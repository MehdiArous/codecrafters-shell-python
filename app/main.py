import sys, os
import shlex

def main():
    # TODO: Uncomment the code below to pass the first stage
    builtin_commands = ["exit", "type", "echo"]
    while True:
        path_value = os.getenv("PATH")
        userInput = input("$ ")
        parts = shlex.split(userInput)
        typeCommand = parts[0]
        if typeCommand.strip() == "exit": break
        elif typeCommand.strip() == "echo":
            print(" ".join(parts[1:]))
        elif typeCommand.strip() == "type":
            command = parts[1]
            if command in builtin_commands:
                print(f"{command} is a shell builtin")
            else:
                paths, found = path_value.split(os.pathsep), False
                for directory in paths:
                    full_path = os.path.join(directory, command)
                    if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                        print(f"{command} is {full_path}")
                        found = True
                        break
                if not found: print(f"{command}: not found")
        else:
            print(f"{typeCommand}: not found")
    pass

if __name__ == "__main__":
    main()
