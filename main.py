# make.fun entry: balanced brackets checker
import glob
import os
import re

BRACKETS = re.compile(rb"[()\[\]{}]")
MATCHING = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {

for path in glob.glob("/input/*.in"):
    name = os.path.basename(path)[:-3]
    with open(path, "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    answers = []
    find_brackets = BRACKETS.finditer
    for line in lines:
        stack = []
        balanced = True
        for match in find_brackets(line):
            byte = match.group()[0]
            if byte in MATCHING:
                if not stack or stack.pop() != MATCHING[byte]:
                    balanced = False
                    break
            else:
                stack.append(byte)
        answers.append("true" if balanced and not stack else "false")
    os.makedirs("/output", exist_ok=True)
    with open(f"/output/{name}.out", "w", encoding="utf-8") as handle:
        if answers:
            handle.write("\n".join(answers) + "\n")
