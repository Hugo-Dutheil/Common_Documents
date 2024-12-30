from genericpath import isfile
import numpy as np
import matplotlib.pyplot as plt
import subprocess
import math
import sys
import os

EXECUTABLE = "./main"
if(len(sys.argv) != 2) :
    print("Error (from python) : invalid input file given\n")
    sys.exit(1)

INPUT_FILE_NAME = sys.argv[1]
print(os.path.abspath(INPUT_FILE_NAME), os.path.isfile(os.path.abspath(INPUT_FILE_NAME)))
if (not os.path.isfile(os.path.abspath(INPUT_FILE_NAME))) :# or INPUT_FILE_NAME.endswith(".kk"):
    print("Error (from python) : given name is not a valid file\n")
    sys.exit(1)

print("Success!\n")

cmd = f"{EXECUTABLE} {INPUT_FILE_NAME}"
subprocess.run(cmd, shell=True)

with open("INFO_FILE.info", "rb") as infoFile :
    INFO = np.loadtxt(infoFile)

print("Hello, world!\n")
