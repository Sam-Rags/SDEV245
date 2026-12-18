#Regex Patterns & Sources
# Google API Key
# \bAIza[0-9A-Za-z_-]{35}\b

# Pulumi Access Token
# \bpul-[0-9a-f]{40}\b

# Vercel Access toekn 2024+ format
# \bvcp_[A-Za-z0-9]{24}\b

# Docker Hub personal access token
# \bdckr_pat_[A-Za-z0-9_-]{20,64}\b

# GitHub personal access token
# \bghp_[0-9A-Za-z]{36}\b

# Accept a directory path or file as input - DONE
# Use regex to detect common secret patterns - DONE
# Output a report of findings (filename, line number, matched string) - DONE
# Include logging and a clear CLI interface (argparse)
# README with explanation of detection logic and usage

import argparse
from pathlib import Path
import re

# Patterns chosen to match for the assignment
patterns = {"GitHub" : r"\bghp_[0-9A-Za-z]{36}\b", 
            "Docker" : r"\bdckr_pat_[A-Za-z0-9_-]{20,64}\b", 
            "Vercel" : r"\bvcp_[A-Za-z0-9]{24}\b", 
            "Pulimi" : r"\bpul-[0-9a-f]{40}\b", 
            "Google" : r"\bAIza[0-9A-Za-z_-]{35}\b"
            }

# Parser object and path variable with help text
parser = argparse.ArgumentParser()
parser.add_argument("path", help="File or directory to scan, can be relative or absolute.")

args = parser.parse_args()

target = Path(args.path)

# if the supplied target is a file it will iterate the file
if target.is_file():
    print("Scanning file: ", target)
    with open(target, "r") as file:
        with open("output.txt", "w") as output:
            for line_number, line in enumerate(file, start=1):
                for name, pattern in patterns.items():
                    matches = re.findall(pattern, line)

                    if matches:
                        for match in matches:
                            output.write(
                                f'Key {match} matches RegEx pattern: {pattern} from {name} on line {line_number}.\n'
                            )
                        print(f'{name} API key detected!')
            content = Path("output.txt").read_text()

# Else if the target is a directory it will iterate the directory, for the purpose of this demo it will
# omit the output.txt file to avoid resursive loops
elif target.is_dir():
    print("Scanning directory: ", target)
    with open("output.txt", "w") as output: 
        for item in target.iterdir():
            if item.is_file():
                if item.name == "output.txt":
                    continue
                with open(item, "r") as file:
                    for line_number, line in enumerate(file, start=1):
                        for name, pattern in patterns.items():
                            matches = re.findall(pattern, line)
                            if matches:
                                for match in matches:
                                    output.write(
                                        f'Key {match} found: {pattern} from {name} on line {line_number} in file {item}.\n'
                                    )
                                print(f'{name} API key detected in file {item}')
                content = Path("output.txt").read_text()
# If an invalid object is passed it will give this error message
else:
    print("Invalid Path")
