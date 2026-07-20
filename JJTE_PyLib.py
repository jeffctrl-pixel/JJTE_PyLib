import random

VERSION = 1
#Constants
PI = 3.1415926535

def init():
    print(f"JJTE_PyLib Version: {VERSION}")

def getProperRand(max=1,offset=0):
    return random.random() * max + offset

def clamp(value, minimum=0, maximum=1):
    return max(minimum, min(value, maximum))