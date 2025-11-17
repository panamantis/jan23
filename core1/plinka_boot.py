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
    PLINKA BOOT
    - starts core1
    -
'''


def boot_core1():

    ## PLINKA
    plinka_is=['entrypoints','paths','perspectives']

    ## ROLES & perspectives
    perspectives=[]
    perspectives+=['from a BOOT perspective: start the api endpoints!']
    perspectives+=['from a vworld (case) perspective:  know your ccms + algs']
    perspectives+=['from a plinka perspective:  entrypoints + paths']

    next_actions=[]
    next_actions+=['pass attention to entrypoint x']  # call function?
    next_actions+=['do path']  #known process or continue?
    next_actions+=['begin as role'] #perspective

    while True:
        action=random.choice(next_actions)
        print ("[plinka] says next action is:  "+action)

        break


    return


if __name__=='__main__':
    branches=['boot_core1']
    for b in branches:
        globals()[b]()



"""
/core1/plinka_caller.py  (boots all)
/core1/activity_listener.py
/core1/tk_echoer.py
/core1/attention_obj.py   (ccm)
/core1/core_ccm.py
"""
































































