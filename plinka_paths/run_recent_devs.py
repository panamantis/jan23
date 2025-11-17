import os,sys
import uuid
import re
import collections
import json
import random


LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"


sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

from vworlds.TKOS_VWORLD_ALGS import step_through_tkos_usage_v1


#0v1#  JC  Mar 23, 2023  Setup


'''
    POINTER / ENTRY TO RECENTLY DEVELOPED CODE
'''


def run_recent_devs():
    b=[]
    b+=['sample tkos usage ala ccm evolution']

    if 'sample tkos usage ala ccm evolution' in b:
        step_through_tkos_usage_v1()

    return


if __name__=='__main__':
    branches=['run_recent_devs']
    for b in branches:
        globals()[b]()
        
       



































































