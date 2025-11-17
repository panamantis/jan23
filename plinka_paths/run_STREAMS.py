import os,sys
import uuid
import re
import collections
import json
import random


LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"


sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")



#0v1#  JC  Apr 12, 2023  Setup


'''
    A STREAM IS:
    - a collection of: paths, vworlds, ccms, projects
'''


def run_TOP_STREAM():
    print ("> recall usenet style of naming")

    print ("> recall iter vworlds")
    print ("> recall plinko has paths")

    return


if __name__=='__main__':
    branches=['run_TOP_STREAM']
    for b in branches:
        globals()[b]()
        
       



































































