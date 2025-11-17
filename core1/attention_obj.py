import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  May  2, 2023  Setup


'''
    ATTENTION OBJECT
    - a ccm but, for now, just a simple object
'''



def dev1():
    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()


"""
/core1/plinka_caller.py  (boots all)
/core1/activity_listener.py
/core1/tk_echoer.py
/core1/attention_obj.py   (ccm)
/core1/core_ccm.py
"""
































































