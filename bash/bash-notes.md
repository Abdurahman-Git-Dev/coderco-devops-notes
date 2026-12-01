# Bash Scripting Notes

My notes and practice exercises from the Bash scripting module of the CoderCo DevOps course.

## Contents
- [Script basics](#script-basics)
- [If statements](#if-statements)
- [While loops](#while-loops)
- [Arrays](#arrays)
- [For loops](#for-loops)
- [break and continue](#break-and-continue)
- [Functions and arguments](#functions-and-arguments)
- [Reading input](#reading-input)
- [Validation and error handling](#validation-and-error-handling)
- [File tests](#file-tests)
- [Strict mode: set -euo pipefail](#strict-mode-set--euo-pipefail)
- [Built-in environment variables](#built-in-environment-variables)
- [Reading and writing files](#reading-and-writing-files)
- [Mini projects](#mini-projects)

---

## Script basics

```bash
#!/bin/bash          # shebang: says which interpreter runs the script

name="Abz"           # no spaces around =
echo "Hello $name"   # double quotes expand variables  → Hello Abz
echo 'Hello $name'   # single quotes are literal       → Hello $name
echo "Today is $(date)"   # $( ) runs a command and inserts its output
```

```bash
chmod +x script.sh   # make it executable
./script.sh          # run it
```

## If statements

Number comparisons: `-eq` equal, `-ne` not equal, `-gt` greater than, `-ge` greater or equal, `-lt` less than, `-le` less or equal.

```bash
# Age checker
age=15

if [ $age -ge 18 ]; then
    echo "Adult"
elif [ $age -ge 13 ] && [ $age -le 17 ]; then
    echo "Teenager"
else
    echo "Child"
fi
```

```bash
# Temperature checker
temp=34

if [ $temp -ge 30 ]; then
    echo "Hot"
elif [ $temp -ge 20 ]; then
    echo "Warm"
elif [ $temp -ge 10 ]; then
    echo "Cold"
else
    echo "Very cold"
fi
```

```bash
# Nested if: scholarship check
age=19
grade=88

if [ $age -gt 18 ]; then
    echo "Eligible based on age"
    if [ $grade -ge 80 ]; then
        echo "Grade requirement met. Scholarship awarded."
    else
        echo "Sorry, you didn't meet the grade requirement."
    fi
else
    echo "Sorry, you aren't eligible."
fi
```

- `&&` = AND (both must be true). `||` = OR (either can be true).

## While loops

```bash
# Count from 2 to 12
count=2
while [ $count -le 12 ]; do
    echo "Count: $count"
    ((count++))
done
```

```bash
# Countdown from 10
count=10
while [ $count -ge 1 ]; do
    echo "Number: $count"
    ((count--))
done
```

```bash
# Even numbers up to 20
count=2
while [ $count -le 20 ]; do
    echo "Even number: $count"
    ((count+=2))
done
```

Always change the counter inside the loop, or it runs forever.

## Arrays

```bash
cars=("BMW" "Mercedes" "Audi" "Porsche")   # each item in its own quotes

echo "${cars[0]}"      # first item → BMW
echo "${#cars[@]}"     # number of items → 4
echo "${cars[@]}"      # all items
```

`("Apple Banana Orange")` is **one** item, because the quotes wrap all three words into a single string.

```bash
# Loop through an array
index=0
while [ $index -lt ${#cars[@]} ]; do
    echo "Car: ${cars[$index]}"
    ((index++))
done
```

```bash
# Loop through it backwards
index=$(( ${#cars[@]} - 1 ))
while [ $index -ge 0 ]; do
    echo "Car: ${cars[$index]}"
    ((index--))
done
```

## For loops

```bash
# C-style
for ((i=1; i<=5; i++)); do
    echo "Number: $i"
done

# Countdown
for ((i=10; i>=1; i--)); do
    echo "Number: $i"
done

# Over an array
fruits=("Apple" "Banana" "Orange")
for fruit in "${fruits[@]}"; do
    echo "Fruit: $fruit"
done

# With seq: seq START STEP END
for number in $(seq 1 8); do echo "$number"; done      # 1 to 8
for number in $(seq 5 5 30); do echo "$number"; done   # 5, 10, 15 ... 30
for number in $(seq 20 -2 2); do echo "$number"; done  # 20, 18 ... 2
```

## break and continue

- `break` stops the loop completely.
- `continue` skips the rest of this round and goes to the next one.

```bash
# Stop at 6: prints 1 to 5
for i in $(seq 1 10); do
    if [ $i -eq 6 ]; then
        break
    fi
    echo "Number: $i"
done
```

```bash
# Skip 4: prints 1, 2, 3, 5, 6, 7, 8
for i in $(seq 1 8); do
    if [ $i -eq 4 ]; then
        continue
    fi
    echo "Number: $i"
done
```

```bash
# In a while loop, increase the counter BEFORE continue,
# otherwise the loop gets stuck on the same number forever
num=1
while [ $num -le 10 ]; do
    if [ $num -eq 7 ]; then
        ((num++))
        continue
    fi
    echo "Num: $num"
    ((num++))
done
```

## Functions and arguments

```bash
hello_world() {
    echo "Hello world"
}

hello_world    # call it
```

| Variable | Meaning |
|---|---|
| `$0` | Script name |
| `$1`, `$2` | First, second argument |
| `$@` | All arguments |
| `$#` | Number of arguments |
| `$?` | Exit code of the last command (0 = success) |

```bash
print_arguments() {
    echo "Number of arguments: $#"
    echo "Argument 1: $1"
    echo "Argument 2: $2"
    echo "All arguments: $@"
}

print_arguments Zane Ali Sam    # separate arguments with spaces, not commas
```

`local` keeps a variable inside the function:

```bash
greet_person() {
    local name="$1"
    echo "Hello, $name"
}

greet_person Hassan
```

## Reading input

```bash
read -p "Enter your name: " name
echo "Hello, $name"
```

```bash
# Use the argument if given, otherwise ask
greet() {
    if [ $# -eq 0 ]; then
        read -p "What is your name? " name
    else
        name="$1"
    fi
    echo "Hello, $name"
}
```

## Validation and error handling

```bash
validate_age() {
    local age=$1

    if [[ ! $age =~ ^[0-9]+$ ]]; then     # regex: digits only
        echo "Invalid input. Please enter a number."
        return 1
    fi

    if (( age < 18 )); then
        echo "You do not meet the age requirement."
        return 1
    fi

    echo "Congratulations, you are eligible."
    return 0
}

read -p "Please enter your age: " user_age
validate_age "$user_age"
exit_code=$?

if (( exit_code != 0 )); then
    echo "Input invalid"
fi
```

```bash
# Remove anything that isn't a letter or number
sanitize_string() {
    local input=$1
    echo "${input//[^a-zA-Z0-9]/}"
}

clean=$(sanitize_string "abz!@#123")   # → abz123
```

```bash
# Stop before dividing by zero
num1=20
num2=0

if [ $num2 -eq 0 ]; then
    echo "Error: can't divide by zero"
    exit 1
fi

echo "Result: $((num1 / num2))"
```

```bash
# Empty input check
read -p "Username: " name
if [ -z "$name" ]; then      # -z = string is empty
    echo "Error: username can't be empty"
    exit 1
fi
```

```bash
# Is a program installed?
if command -v git &>/dev/null; then
    echo "Git is installed"
else
    echo "Git isn't installed"
fi
```

- `return` exits a **function** with a code. `exit` stops the **whole script**.
- Exit code `0` means success. Anything else means something went wrong.

## File tests

| Test | True if |
|---|---|
| `-e file` | It exists |
| `-f file` | It's a regular file |
| `-d dir` | It's a directory |
| `-r file` | It's readable |
| `-w file` | It's writable |
| `-x file` | It's executable |
| `-z "$var"` | The string is empty |

```bash
read -p "Enter filename: " file

if [[ -f $file ]]; then
    echo "File exists"
else
    echo "File doesn't exist"
fi

[[ -r $file ]] && echo "Readable"
[[ -w $file ]] && echo "Writable"
[[ -x $file ]] && echo "Executable"
```

## Strict mode: set -euo pipefail

| Option | Long form | What it does |
|---|---|---|
| `set -e` | `set -o errexit` | Stop the script as soon as a command fails |
| `set -u` | `set -o nounset` | Treat unset variables as an error |
| `set -x` | `set -o xtrace` | Print each command before it runs (debugging) |
| `set -o pipefail` | | A pipeline fails if **any** command in it fails, not just the last one |

```bash
false | echo "hi"; echo $?                   # 0: the failure is hidden
set -o pipefail; false | echo "hi"; echo $?  # 1: the failure is caught
```

Production scripts usually start with:

```bash
#!/bin/bash
set -euo pipefail
```

## Built-in environment variables

```bash
echo "Home directory: $HOME"
echo "User: $USER"
echo "Current directory: $PWD"
echo "Shell: $SHELL"
echo "Command search path: $PATH"
echo "Language: $LANG"
echo "OS type: $OSTYPE"
```

## Reading and writing files

```bash
# Read a file line by line
read_file() {
    local file_path="$1"
    while IFS= read -r line; do
        echo "$line"
    done < "$file_path"
}

# Write to a file
write_to_file() {
    local file_path="$1"
    local data="$2"
    echo "$data" > "$file_path"
}

write_to_file "file.txt" "Hello World"
read_file "file.txt"
```

```bash
# Checksums: check a file hasn't been changed
sha256sum file.txt            # macOS: shasum -a 256 file.txt

compare_checksums() {
    if [[ "$1" == "$2" ]]; then
        echo "Checksums match"
    else
        echo "Checksums don't match. File integrity at risk."
    fi
}
```

## Mini projects

### Calculator

```bash
calculator() {
    read -p "Enter first number: " num1
    read -p "Enter second number: " num2

    echo "Addition: $((num1 + num2))"
    echo "Subtraction: $((num1 - num2))"
    echo "Multiplication: $((num1 * num2))"

    if [[ $num2 -eq 0 ]]; then
        echo "Can't divide by zero"
    else
        echo "Division: $((num1 / num2))"
    fi
}

calculator
```

### Backup script

Copies every `.txt` file from a folder into a new timestamped backup folder.

```bash
backup_txt_files() {
    read -p "Enter the source directory: " source

    if [[ ! -d "$source" ]]; then
        echo "Directory doesn't exist. Please try again."
        return 1
    fi

    timestamp=$(date +"%Y-%m-%d_%H-%M")
    backup_dir="backup_$timestamp"
    mkdir "$backup_dir"

    cp "$source"/*.txt "$backup_dir"
    count=$(find "$source" -maxdepth 1 -type f -name "*.txt" | wc -l)

    echo "Backup directory created: $backup_dir"
    echo "Files backed up: $count"
}

backup_txt_files
```

### File missions

```bash
# Create a directory with three files and list them
mkdir Arena
touch Arena/warrior.txt Arena/mage.txt Arena/archer.txt   # spaces, not commas
ls Arena

# Check whether a file exists
if [[ -f Arena/hero.txt ]]; then
    echo "Hero found!"
else
    echo "Hero missing!"
fi

# Copy all .txt files into a backup folder
mkdir Backup
cp Arena/*.txt Backup/
```

```bash
# Create files, then archive one if it exists
mkdir -p Battlefield
touch Battlefield/knight.txt Battlefield/sorcerer.txt Battlefield/rogue.txt

if [[ -f Battlefield/knight.txt ]]; then
    mkdir -p Archive
    mv Battlefield/knight.txt Archive/
fi

ls Battlefield Archive
```

### Count the lines in a file

```bash
if [[ -z "$1" ]]; then
    echo "No file provided"
else
    wc -l "$1"
fi
```

### Sort .txt files by size

```bash
if [[ -d "$1" ]]; then
    du -k "$1"/*.txt | sort -n
fi
```

### Search .log files for a word

```bash
# Usage: ./search.sh <directory> <word>
if [[ -d "$1" ]]; then
    grep -l "$2" "$1"/*.log     # -l prints only the file names
fi
```

### Watch a directory for changes

```bash
# Logs every change in a directory with a timestamp (needs fswatch on macOS)
dir="$1"
log_file="change_log.txt"

if [[ ! -d "$dir" ]]; then
    echo "Directory doesn't exist"
    exit 1
fi

fswatch "$dir" | while IFS= read -r line; do
    echo "$(date +"%Y-%m-%d %H:%M:%S") $line" >> "$log_file"
done
```