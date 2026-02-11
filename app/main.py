import sys, os
import shlex, subprocess, shutil

def find_executable(command):
    for directory in os.getenv("PATH").split(os.pathsep):
        full_path = os.path.join(directory, command)
        if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
            return full_path
    return None
    # one liner: return shutil.which(command)

def cmd_type(*args):
    if not args: return
    command = args[0]
    if command in BUILTIN_COMMANDS: 
        print(f"{command} is a shell builtin")
    else:
        path = shutil.which(command)
        print(f"{command} is {path}" if path else f"{command}: not found")

def cmd_exit(*args):
    sys.exit(0) 

def cmd_echo(*args):
    print(" ".join(args))

def cmd_pwd(*args):
    print(os.getcwd())

def cmd_cd(*args):
    if not args: return
    absPath = os.path.abspath(os.path.expanduser(args[0]))
    if os.path.exists(absPath):
        os.chdir(absPath)
    else:
        print(f"cd: {absPath}: No such file or directory")

BUILTIN_COMMANDS = {
    "exit": cmd_exit,
    "echo": cmd_echo,
    "type": cmd_type,
    "pwd": cmd_pwd,
    "cd": cmd_cd,
}

def main():
    # TODO: Uncomment the code below to pass the first stage
    while True:
        userInput = input("$ ")
        userCommand = shlex.split(userInput)
        if not userCommand: continue 
        command, *args = userCommand
        if command in BUILTIN_COMMANDS:
            BUILTIN_COMMANDS[command](*args)
            continue
        if find_executable(command):
            subprocess.run(userCommand)            
        else: print(f"{command}: not found")

if __name__ == "__main__":
    main()
