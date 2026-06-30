import sys
import os
sys.path.append(os.path.abspath('./core'))
sys.path.append(os.path.abspath('./modules'))
from Blockchain import Blockchain
from Commands import Commands

def printBlock(block):
    for b in block:
        print(b)

if __name__ == "__main__":
    blockchain = Blockchain()
    Commands.start(blockchain)

