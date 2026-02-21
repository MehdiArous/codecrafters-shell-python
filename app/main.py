import sys, os, readline
import shlex, subprocess, shutil
from contextlib import nullcontext
from enum import Enum 

class RedirectType(Enum):
    stdout = "stdout"
    stderr = "stderr"

REDIRECT_MODS = {
    ">": ("w", RedirectType.stdout),
    "1>": ("w", RedirectType.stdout),
    "2>": ("w", RedirectType.stderr),
    ">>": ("a", RedirectType.stdout),
    "1>>": ("a", RedirectType.stdout),
    "2>>": ("a", RedirectType.stderr),
}

def get_context(args):
    op = args[-2] if len(args) > 1 else None
    ctx = open(args[-1], mode=mode[0]) if (mode:=REDIRECT_MODS.get(op, None)) else nullcontext()
    return (ctx, mode, args[:-2] if mode else args)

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
    ctx, mode, args = get_context(args)
    with ctx as f: 
        print(" ".join(args), file=f if mode and mode[1] is RedirectType.stdout else sys.stdout)

def cmd_pwd(*args):
    print(os.getcwd())

def cmd_cd(*args):
    if not args: return
    absPath = os.path.abspath(os.path.expanduser(args[0]))
    if os.path.exists(absPath):
        os.chdir(absPath)
    else:
        print(f"cd: {absPath}: No such file or directory")

def cmd_autoComplete(text, state):
    options = [option for option in BUILTIN_COMMANDS if option.startswith(text)]
    for dir in os.getenv("PATH").split(os.pathsep):
        if not os.path.isdir(dir):
            continue
        for f in os.listdir(dir):
            full_path = os.path.join(dir, f)
            if f.startswith(text) and shutil.which(full_path):
                options.append(f) 
    options = set(options)
    options = sorted(options)
    if state >= len(options): return None 
    match = options[state]
    if len(options) == 1: match += " "
    return match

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
        readline.set_completer(cmd_autoComplete)
        readline.parse_and_bind("tab: complete")
        userInput = input("$ ")
        userCommand = shlex.shlex(userInput, posix=True)
        userCommand.whitespace_split = True
        userCommand = list(userCommand)
        if not userCommand: continue 
        command, *args = userCommand
        if command in BUILTIN_COMMANDS:
            BUILTIN_COMMANDS[command](*args)
            continue
        if find_executable(command):
            ctx, mode, args = get_context(args)
            with ctx as f:
                subprocess.run([command]+args, 
                               stdout=f if mode and mode[1] is RedirectType.stdout else None,
                               stderr=f if mode and mode[1] is RedirectType.stderr else None,
                            )            
        else: print(f"{command}: not found")

if __name__ == "__main__":
    main()
