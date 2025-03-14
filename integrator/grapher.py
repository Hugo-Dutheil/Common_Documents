from genericpath import isfile
import numpy as np
import matplotlib.pyplot as plt
import subprocess
import math
import sys
import os


plt.switch_backend('TkAgg')

try:
    INFO_FILE = os.path.find("INFO_FILE.info")
except: 

EXECUTABLE = "./main"

if (len(sys.argv) != 2):
    print("Error (from python) : invalid input file given\n")
    sys.exit(1)

INPUT_FILE_NAME = sys.argv[1]
print(os.path.abspath(INPUT_FILE_NAME),
      os.path.isfile(os.path.abspath(INPUT_FILE_NAME)))
if (not os.path.isfile(os.path.abspath(INPUT_FILE_NAME)))
or (not INPUT_FILE_NAME.endswith(".kk")):
    print("Error (from python) : given input is not a valid file\n")
    sys.exit(1)

print("Success!\n")

cmd = f"{EXECUTABLE} {INPUT_FILE_NAME}"
subprocess.run(cmd, shell=True)
lines = ""
with open(f'INFO_FILE.info') as f:
    for line in f:
        if (not line.startswith('%')):
            lines += line
#    lines = (line for line in f if not line.startswith('%'))
    INFO = np.loadtxt(lines, delimiter=',', skiprows=1)
print(INFO)

print("Hello, world!\n")
