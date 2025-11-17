import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)

sys.path.insert(0,LOCAL_PATH+"../")
sys.path.insert(0,'c:/mods')
from mod_execute.mod_execute import The_Execute_Command


#0v1#  JC  Mar 22, 2023  Setup


'''
    Call:
    mod_execute.py
    - really just here to test import
'''


class Wrap_Executor(The_Execute_Command):
    def __init__(self):
        super(Wrap_Executor,self).__init__()
        return

def dev1():
    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       