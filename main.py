# make.fun entry
import glob, os
pairs = {")": "(", "]": "[", "}": "{"}
for path in glob.glob("/input/*.in"):
    name = os.path.basename(path)[:-3]
    out = []
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    for line in lines:
        stack = []
        ok = True
        for ch in line:
            if ch in "([{":
                stack.append(ch)
            elif ch in pairs:
                if not stack or stack.pop() != pairs[ch]:
                    ok = False
                    break
        out.append("true" if ok and not stack else "false")
    os.makedirs("/output", exist_ok=True)
    with open(f"/output/{name}.out", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + ("\n" if out else ""))
