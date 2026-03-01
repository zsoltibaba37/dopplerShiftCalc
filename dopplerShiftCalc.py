#!/usr/bin/env python
# -*- coding: UTF-8 -*-

__author__ = "Zsolt Peto"
__license__ = "MIT"
__copyright__ = "Copyright 2026"
__version__ = "0.1"
__status__ = "In progress"

from sys import argv, exit
import datetime
import os
from termcolor import cprint

#os.system('cls' if os.name == 'nt' else 'clear')

d = datetime.datetime.now()

exampleD = 435.4
exampleU = 145.85

U = 0.003 # 70cm
V = 0.001 # 2m

##################################################################
########## Inspections ########## 

def linea():
    print("----------------------------------------")

def usage():
    print(f"{argv[0]} {__version__}")
    print(f"{__copyright__} {__author__}\n")
    cprint("Usage:", "blue")
    print(f"$> python {argv[0]} {exampleD} {exampleU}\n")

def colPr():
    print("  Copy RX and Shift Column to Chirp")
    cprint("      Rx Freq   Tx Freq       Shift", "yellow")

if len(argv) < 3:
    usage()
    print(f"Need Downlink and Uplink Frequency !!! \n")
    exit(1)

try:
    x = float(argv[1])
    y = float(argv[2])
    if x <= 0:
        raise ValueError
    if y <= 0:
        raise ValueError
except ValueError:
    usage()
    print("Use float number !")
    print("The number is zero or smaller then zero\n")
    exit()


##################################################################

linea()
print("     - Doppler Shift Calculation -")
linea()

##################################################################
########## Calculations ########## 


# If the Downlink Frequency UHF
if x > y:
    cprint("        Downlink UHF Uplink VHF", "yellow")
    linea()
    colPr()
    for i in range(3, 0, -1):
        a = x+(i*U)
        b = y-(i*V)
        print(f" +{i} : {a:.3f} : {b:.3f}   -  {a-b:.3f}")
    
    # Middle frequency - argv[1] and argv[2]
    cprint(f"  M : {x:.3f} : {y:.3f}   -  {x-y:.3f}", "green")
    
    for i in range(1, 4, 1):
        a = x-(i*U)
        b = y+(i*V)
        print(f" -{i} : {a:.3f} : {b:.3f}   -  {a-b:.3f}")
    
# If the Downlink Frequency VHF
elif y > x:
    cprint("        Downlink VHF Uplink UHF", "yellow")
    linea()
    colPr()
    for i in range(3, 0, -1):
        a = x+(i*V)
        b = y-(i*U)
        print(f" +{i} : {a:.3f} : {b:.3f}   +  {(a-b)*-1:.3f}")
    
    # Middle frequency - argv[1] and argv[2]
    cprint(f"  M : {x:.3f} : {y:.3f}   +  {(x-y)*-1:.3f}", "green")
    
    for i in range(1, 4, 1):
        a = x-(i*V)
        b = y+(i*U)
        print(f" -{i} : {a:.3f} : {b:.3f}   +  {(a-b)*-1:.3f}")
elif x == y:
    print("   The two number is equal !")


##################################################################
########## Date print ##########
linea()
print("        ", end='')
cprint(d.strftime("%c"), "green")
linea()
exit()
########## END ##########
