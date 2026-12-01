# Linux & DevOps Cheat Sheet

## File Commands
- `touch` → create empty file
- `echo` → print/write text to file (`>` overwrite, `>>` append)
- `cat` → view file contents / combine files
- `grep` → search for text in files
- `grep -n` → also shows the line number of the text
- `head` → view first 10 lines (or `-n` for specific lines)
- `tail` → view last 10 lines (or `-n`)
- `nl file.txt` → shows a file with line numbers
- Pipes `|` → combine commands

```bash
head -n 5 file.txt | tail -n 2
```

## File Operations
- `cp` → copy files/directories (`-r` for directories)
- `mv` → move/rename files or directories
- `rm` → remove files
- `rm -r` → remove directories with contents
- `mkdir` → create directories (`-p` for nested)
- `rmdir` → remove empty directories
- Handle spaces in names → quotes `" "` or backslash `\`

## Vim Basics
- Modes: Normal/Command (`Esc`), Insert (`i`), Visual (`v`)
- Delete: `x` (char), `dw` (word), `dd` (line)
- Copy/Paste: `yw` (word), `yy` (line), `p` (paste)
- Navigation: `0` (start of line), `$` (end of line), `:number` (go to line)
- Undo/Redo: `u` / `Ctrl+R`
- Find: `/word` → next `n`, previous `N`
- Syntax highlighting: `:syntax on`
- Line numbers: `:set number` / `:set nonumber`
- Save and exit: `:wq` (quit without saving: `:q!`)

## Shell & Environment
- `bash` → default shell on most Linux systems
- `echo $SHELL` → check shell
- `echo $PATH` → directories Linux searches for commands
- `cat /etc/shells` → list installed shells
- `sudo apt-get` → manage software packages
- `zsh` → alternative shell, change with `chsh -s $(which zsh) $(whoami)`

## Linux File System
| Path | Purpose |
|---|---|
| `/` | root directory |
| `/home` | user folders |
| `/etc` | system/config files |
| `/bin` | essential commands |
| `/var` | changing data (logs, temp) |
| `/usr` | user-installed programs |
| `/tmp` | temporary files |
| `/lib` | shared libraries |
| `/root` | root user's home |
| `/dev` | device files |
| `/boot` | boot files |

- `cd ~` → go to home
- `cd /` → go to root
- `cd ~/.` + `Tab` → navigate hidden dirs

## Users & Groups
- `sudo useradd <user>` → create user
- `sudo passwd <user>` → set user password
- `su - <user>` → switch user
- `sudo usermod -aG <group> <user>` → add user to group
- `sudo deluser <user> sudo` → remove sudo
- `sudo groupadd <group>` → create group
- `sudo gpasswd -d <user> <group>` → remove user from group
- `sudo groupdel <group>` → delete group

## Permissions & Sudo
- `ls -l` → show type, permissions, owner, group, size, date
- `ls -a` → show hidden files
- Permissions: `r` = read, `w` = write, `x` = execute (owner/group/others)
- `-` = file, `d` = directory
- Number after permissions = link count
- `sudo` → run command with admin privileges
- `sudo su` → switch to root

## Linux Permissions

### Permission values
| Permission | Value |
|---|---|
| `r` | 4 |
| `w` | 2 |
| `x` | 1 |
| `-` | 0 |

### Common permission sets
| Set | Value | Sum |
|---|---|---|
| `rwx` | 7 | 4+2+1 |
| `rw-` | 6 | 4+2 |
| `r-x` | 5 | 4+1 |
| `r--` | 4 | 4 |
| `-wx` | 3 | 2+1 |
| `-w-` | 2 | 2 |
| `--x` | 1 | 1 |
| `---` | 0 | 0 |

### How to convert to octal
1. Split permissions into 3 groups: owner | group | others
2. Add the values within each group
3. Combine the three results into one number

Example: `rwxr-x---` → owner = 7, group = 5, others = 0 → `750`

### Order of digits
- 1st = Owner
- 2nd = Group
- 3rd = Others

### chmod (numeric)
```bash
chmod 750 file.txt   # Owner rwx, Group r-x, Others ---
chmod 755 file       # Owner rwx, Group r-x, Others r-x
chmod 644 file       # Owner rw-, Group r--, Others r--
chmod 700 file       # Owner rwx only
chmod 600 file       # Owner rw- only
```

### chmod (symbolic)
```bash
ls -l file.txt              # -rw-r--r--
chmod u+x file.txt          # add user execute → -rwxr--r--
chmod g-w file.txt          # remove group write
chmod u+x,g+r,o-w file.txt  # multiple permissions
chmod ug=rw,o=x file.txt    # set exact permissions
```

## Change Owner & Group
```bash
sudo chown username file             # change owner only
sudo chown username:group file       # change owner AND group
sudo chown -R newuser:admin2 my-dir/ # -R = recursive, applies to all files and subdirectories
sudo chgrp group file                # change group only
```
- `ls -l` → shows permissions, owner and group
- Format: `-rwxrwxrwx owner group size date file`

## Output/Input Redirection
- `>` → send output to a file (overwrite)
- `>>` → send output to a file (add to end)
- `<` → read input from a file
- `2>` → send error messages to a file
- `&>` → send output and errors to a file
- `2>/dev/null` → throw error messages away

```bash
echo "text" > file.txt           # put text in file
cat < file.txt                   # show file contents
ls fake 2> error.txt             # save error message
ls fake my-dir &> alloutputs.txt # save output and errors
```

## Linux Scripting & Environment Variables
- Temporary variable: `export MY_VAR="Hello world"`
- Show variable value: `echo $MY_VAR`
- Permanent variable:
  1. `vim ~/.zshrc`
  2. Press `i` (insert mode)
  3. Write `export MY_VAR="Hello world"` at the bottom
  4. Save and exit Vim (`Esc`, then `:wq`)
  5. Apply immediately: `source ~/.zshrc`
- PATH variable: `$PATH` → directories the shell searches for commands
- Add directory to PATH: `export PATH=$PATH:/home/ubuntu`
- Scripts:
  - Edit script: `vim greet.sh`
  - Make executable: `chmod +x greet.sh`
  - Run script: `./greet.sh`

## Aliases
- Temporary alias: `alias name='command'`
- Example: `alias hello='echo "Hello world"'`
- Permanent alias:
  1. Open `.zshrc`: `vim ~/.zshrc`
  2. Press `i` (insert mode) and add `alias hello='echo "Hello world"'` at the bottom
  3. Save and exit Vim: `:wq`
  4. Apply immediately: `source ~/.zshrc`
- Run alias: type its name (e.g. `hello`)

## File Search
```bash
find . -name "file.txt"       # by name
find . -type f                # files
find . -type d                # directories
find . -size +10M             # bigger than 10MB
find . -size -500k            # smaller than 500KB
find . -size 1033c            # exactly 1033 bytes
find . -mtime -1              # modified in the last day
find . -perm 644              # by permissions
find . -user username         # by user
find . -name "*.tmp" -delete  # delete matching files
```

## sed

### Print lines
```bash
sed -n '5p' file.txt     # shows only line 5
sed -n '3,7p' file.txt   # shows lines 3 to 7
```

### Search & replace
```bash
sed 's/old/new/' file.txt     # replaces only the first "old" on each line
sed 's/old/new/g' file.txt    # replaces every "old" on each line
sed -i 's/old/new/g' file.txt # saves the changes to the file
```
On macOS, use `sed -i '' 's/old/new/g' file.txt`.

### Delete lines
```bash
sed '5d' file.txt      # removes line 5 from output
sed '3,7d' file.txt    # removes lines 3 through 7 from output
```

### Pattern-based print/delete
```bash
sed -n '/pattern/p' file.txt  # only shows lines that match
sed '/pattern/d' file.txt     # hides all matching lines
```

### Useful flags
- `-n` → don't print everything (only what you explicitly print)
- `-i` → change the file permanently

## sort
```bash
sort file.txt              # alphabetically (A–Z)
sort -r file.txt           # reverse order (Z–A)
sort -n file.txt           # by number instead of text
sort -nr file.txt          # numbers in reverse
sort -f file.txt           # ignore case (A = a)
sort -k 2 file.txt         # by column 2 (space/tab separated)
sort -u file.txt           # remove duplicates automatically
sort -t ',' -k 2 file.csv  # by column 2, comma separated
```

## uniq
Remember: `uniq` only removes duplicates that are next to each other, so it only works properly on sorted input.

```bash
uniq file.txt     # remove consecutive duplicate lines
uniq -d file.txt  # show only duplicate lines
uniq -u file.txt  # show only unique (non-duplicate) lines
uniq -c file.txt  # count occurrences, e.g. "3 apple" = apple appeared 3 times
uniq -i file.txt  # case-insensitive
```

### Full dedup pipeline (common use)
```bash
sort file.txt | uniq     # remove all duplicates
sort file.txt | uniq -u  # show only lines that appear once
sort file.txt | uniq -d  # show only lines that appear more than once
```

## strings
```bash
strings file              # show readable text in a file
strings -n X file         # only show text with at least X characters
strings file | grep word  # look for specific words in the text
strings -a file           # check all parts of a file
strings -d file           # check only data parts of a file
strings file | grep pass  # find passwords or hints in a program/file
```

## base64
```bash
base64 file                     # encode a file
base64 -d file                  # decode a file
echo "text" | base64            # encode text directly
echo "base64text" | base64 -d   # decode text directly
```
- Purpose: convert binary to text, safely send or store data in text form, extract hidden info from files
- **Important:** base64 is encoding, not encryption. Anyone can decode it.

## gzip: compress or unzip files
Think of it like zipping a file to make it smaller. It creates a file ending in `.gz`.

```bash
gzip myfile.txt         # makes myfile.txt.gz (the original is replaced)
gzip -d myfile.txt.gz   # unzip it
gunzip myfile.txt.gz    # also restores the original myfile.txt
```

## xxd: view or convert files in hexadecimal
Shows the raw data inside a file, every byte as hex numbers. Useful for looking at binary files, debugging or reverse engineering.

```bash
xxd myfile.txt                      # show contents as hex
xxd -r hexfile.txt > original.txt   # reverse it back (hex normal file)
```

## tr: translate characters
`tr` is used to change characters in text.

```bash
tr 'a-z' 'A-Z' < file.txt   # convert lowercase to uppercase
```

## Bandit Games
Practised these commands on [OverTheWire Bandit](https://overthewire.org/wargames/bandit/), completing levels 0 - 16. Level passwords are not included.