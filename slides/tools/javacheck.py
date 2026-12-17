#!/usr/bin/env python3
"""Compile-check every ```java block in the given markdown files.

Usage: javacheck.py [--cp CLASSPATH] FILE.md [FILE.md ...]

Each block is compiled on its own with `javac --release 17`. Blocks are
adapted so teaching-style snippets compile:
  * top-level `public` modifiers are dropped (except on a class named Main,
    which is written to Main.java)
  * blocks with no type declaration are wrapped, first as a class body,
    then as a method body
Blocks containing literal `...` elisions are reported as SKIP.
Blocks failing only on undeclared symbols are CTX (need surrounding context);
any other compile error is FAIL.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

IMPORTS = """import java.io.*;
import java.math.*;
import java.nio.file.*;
import java.time.*;
import java.time.format.*;
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
"""
TYPE_DECL = re.compile(r"^(?:public\s+|abstract\s+|final\s+|sealed\s+)*(?:class|interface|record|enum)\s+(\w+)", re.M)
FENCE = re.compile(r"^(?P<prefix>[\s>]*)(?P<fence>`{3,}|~{3,})\s*(?P<info>.*)$")


def extract(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    out, cur, start = [], None, 0
    for i, line in enumerate(lines, 1):
        m = FENCE.match(line)
        if cur is None:
            if m and m.group("info").strip().split(":")[0].split()[:1] == ["java"]:
                cur, start, fch, flen = [], i, m.group("fence")[0], len(m.group("fence"))
        else:
            if m and m.group("fence")[0] == fch and len(m.group("fence")) >= flen and not m.group("info").strip():
                out.append((start, cur))
                cur = None
            else:
                cur.append(re.sub(r"^[\s>]*?(?=\S|$)", lambda mm: mm.group(0).replace(">", ""), line))
    return out


def dedent(block):
    ind = min((len(l) - len(l.lstrip()) for l in block if l.strip()), default=0)
    return [l[ind:] if l.strip() else "" for l in block]


def prepare(block):
    code = "\n".join(dedent(block))
    code = re.sub(r"^public\s+(?=(?:abstract\s+|final\s+)*(?:class|interface|record|enum)\s+(?!Main\b))", "", code, flags=re.M)
    return code


def javac(src, name, cp, tmp):
    d = Path(tmp)
    (d / name).write_text(src, encoding="utf-8")
    cmd = ["javac", "--release", "17", "-Xlint:none", "-proc:none", "-d", str(d / "out"), str(d / name)]
    if cp:
        cmd[1:1] = ["-cp", cp]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode == 0, (r.stderr or r.stdout).strip()


def check(code, cp):
    with tempfile.TemporaryDirectory(dir=str(Path(tempfile.gettempdir()) / "javacheck-tmp")) as tmp:
        if TYPE_DECL.search(code):
            return javac(IMPORTS + code + "\n", "Main.java", cp, tmp)
        attempts = [
            IMPORTS + "class Fragment {\n" + code + "\n}\n",
            IMPORTS + "class Fragment {\nvoid f() throws Exception {\n" + code + "\n}\n}\n",
        ]
        errs = []
        for a in attempts:
            ok, err = javac(a, "Fragment.java", cp, tmp)
            if ok:
                return True, ""
            errs.append(err)
        # prefer whichever attempt got furthest: fewest non-symbol errors
        def score(e):
            msgs = re.findall(r"error: (.*)", e)
            return sum(1 for m in msgs if not m.startswith(("cannot find symbol", "package ")))
        return False, min(errs, key=score)


def main():
    args = sys.argv[1:]
    cp = None
    if args and args[0] == "--cp":
        cp, args = args[1], args[2:]
    (Path(tempfile.gettempdir()) / "javacheck-tmp").mkdir(exist_ok=True)
    total = {"PASS": 0, "CTX": 0, "FAIL": 0, "SKIP": 0}
    for f in args:
        for start, block in extract(f):
            code = prepare(block)
            bare = re.sub(r'"(?:\\.|[^"\\])*"', '""', code)       # drop string literals
            bare = re.sub(r"//.*$", "", bare, flags=re.M)               # drop line comments
            bare = re.sub(r"\b\w+(?:<[^>]*>)?\.\.\.\s+\w+", "", bare)  # varargs declarations
            if "..." in bare:
                status, msg = "SKIP", "contains elision"
            else:
                ok, msg = check(code, cp)
                status = "PASS" if ok else "FAIL"
                if not ok:
                    msgs = re.findall(r"error: (.*)", msg)
                    if msgs and all(m.startswith(("cannot find symbol", "package ")) for m in msgs):
                        status = "CTX"
            total[status] += 1
            first = msg.splitlines()[0] if msg else ""
            print(f"{status:4} {f}:{start} {first}")
            if status == "FAIL":
                for extra in msg.splitlines()[1:6]:
                    print("       " + extra)
    print("TOTAL", total)


if __name__ == "__main__":
    main()
