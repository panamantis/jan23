import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
#sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  May 12, 2023  Setup


'''
    LOCAL CAPABILITY  (or z800 nearby)
    - part of convergence. stick to applied.
'''


def request_local_capability(needs=[]):
    return
    
def develop_local_capability(needs=[]):
    return



def dev_ping_z800_waitress():
    print ("[ ]  ping waitress (oh, maybe via local?)")
    print ("a_waitress -> ai exe ->")

    ##http://127.0.0.1:5025/run/hello_world_function_no_parameters
    # Or how to run on remote machine?

    print ("ALGCHAIN !")
    #> jany23/algchain/algchain_api_flask.py

    #> mods_caps
    # ai_server_api  algchain_z800.py


    return



if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































