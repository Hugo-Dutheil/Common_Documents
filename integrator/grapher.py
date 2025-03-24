from genericpath import isfile
import numpy as np
import matplotlib.pyplot as plt
import subprocess
import math
import sys
import os
from time import sleep

plt.switch_backend('TkAgg')

########################################
############## Variables ###############
########################################

EXECUTABLE = "./main"
INPUT_FILE_NAME = sys.argv[1]
OUTPUT_FILE = "outputFile.cc"
VARFILE_ENDING = "_results.OUT"
VARS = []
PARAMS = []
RANGE = [[],[]]
PARAM_DEPEND = []


########################################
############## Functions ###############
########################################

def sepeterateLine (buff : str):
    retBuff = []
    tempBuff = ""
    i = 0
    print(len(buff))
    while i != len(buff) :
        if buff[i] == ',' or i == len(buff)-1:
            retBuff.append(tempBuff)
            tempBuff = ""
        else :
            tempBuff += buff[i] 
            print(tempBuff)
        i += 1
    if len(retBuff) > 1 :
     if  retBuff[1].isdigit():
         return retBuff, "var" 
    return retBuff, "param" 

def deleteOutputFiles() :
    deleteCmd = "rm -f *.OUT"
    subprocess.run(deleteCmd, shell=True)
    return 

########################################
######### check file presence ##########
########################################

if not os.path.exists("INFO_FILE.info") :
    print("Error : No Info file found. abort")
    sys.exit(1)

if (len(sys.argv) != 2):
    print("Error (from python) : invalid input file given\n")
    sys.exit(1)

# print(os.path.abspath(INPUT_FILE_NAME),
#       os.path.isfile(os.path.abspath(INPUT_FILE_NAME)))
if (not os.path.isfile(os.path.abspath(INPUT_FILE_NAME))) or (not INPUT_FILE_NAME.endswith(".kk")):

    print("Error (from python) : given input is not a valid file\n")
    sys.exit(1)

########################################
########### Execute filed ##############
########################################

cmd = f"{EXECUTABLE} {INPUT_FILE_NAME};"# execute main 
cmd +=f"make outputFile;"                    # compile the output file
cmd +=f"./outputFile"                        # execute output
subprocess.run(cmd, shell=True)

########################################
####### Analyse the output file ########
########################################

lines = []
with open(f'INFO_FILE.info') as f:
    for line in f:
        if (not line.startswith('%')):
            lines.append(line)
    for line in lines :
        lineContent, parOrVar = sepeterateLine(line)
        if parOrVar == "param" :
            PARAMS.append(lineContent[0])
            PARAM_DEPEND.append(lineContent[1:])
        else :
            VARS.append(lineContent[0])
            RANGE[0].append(lineContent[1])
            RANGE[1].append(lineContent[2])
#    lines = (line for line in f if not line.startswith('%'))
for param in PARAMS :
    FILE_NAME = param + VARFILE_ENDING
    print(FILE_NAME)
    if(not os.path.isfile(FILE_NAME)) :
        print('Error : Could not find variable file for variable {0}. abort'.format(param))
        sys.exit(1)
    param_data = np.loadtxt(FILE_NAME)

########################################
########### Create the loops ###########
########################################




########################################
########### Cleaning up ################
########################################

# deleteOutputFiles()
