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

'''


def list_codebase_capabilities():
    
    recall=[]
    recall+=['username2twitter @z800']
    recall+=['youtube download & transcribe']
    recall+=['alg_places']

    ## Actually a super long list
    #- ask gpt-4 what the code in each of the directories does

    return


def dev1():
    print ("Standardized capability matrix")
    
    me={}
    cmatrix={}
    algchain={}

    c=0
    while True:
        c+=1
        b=[]
        b+=['list']
        b+=['execute']
        b+=['pass_attention']

        if c>3:break


    print ("Done dev1")
    return


if __name__=='__main__':
    branches=['list_codebase_capabilities']
    branches=['dev1']

    for b in branches:
        globals()[b]()


































































