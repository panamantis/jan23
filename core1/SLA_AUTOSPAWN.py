import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

from algchain.EXECUTOR_ABSTRACT import Wrap_Executor

#from RUN_TK_FOREVER_SERVICE import run_tk


#0v1#  JC  May  2, 2023  Setup


'''
    AUTO SPAWN
    - pre-TK
'''
Exe=Wrap_Executor()

def sla_check_pent_services():
    print ("pent_ccm? pent_vworld?")
    return

def sla_check_core1():
    return

def sla_iter_registered_capabilities():
    return


def run_sla_core1():
    logs=[]

    method=['direct_imports','api_calls','exe_calls']
    method=['direct_imports'] #ok
    method=['exe_calls']

    b=[]
    b+=['tk_echoer.py']
    b+=['plinka_boot.py']
    b+=['activity_listener.py']

    if 'tk_echoer.py' in b:
        if 'direct_imports' in method:
            from tk_echoer import run_tk_forever_service
            run_tk_forever_service(cycles=1)
            logs+=['tk_echoer ran']
        elif 'exe_calls' in method:
            print ("[info] calling: tk_echoer (checking if running)")
            ## If not running, run it
            is_running=Exe.is_running('RUN_TK_FOREVER')
            print ("[info] is_running: "+str(is_running))
            if is_running:
                logs+=['tk_echoer already running']
            else:
                cmd='python RUN_TK_FOREVER_SERVICE.py'
                ppath=LOCAL_PATH+"../"
                Exe.execute(cmd,cwd=ppath,visible=True,background=True)
                logs+=['spawned tk_echoer']

    if 'activity_listener.py' in b:
        if 'direct_imports' in method:
            from activity_listener import listen_to_all
            listen_to_all()
            logs+=['activity_listener ran']

        elif 'exe_calls' in method:
            print ("[info] check if activity_listener is running")
            ## If not running, run it
            is_running=Exe.is_running('activity_listener.py')
            print ("[info] is_running: "+str(is_running))
            if is_running:
                logs+=['activity listener already running']
            else:
                cmd='python activity_listener.py'
                ppath=LOCAL_PATH
                Exe.execute(cmd,cwd=ppath,visible=True,background=True)
                logs+=['spawned activity_listener']

    if 'plinka_boot.py' in b:
        print ("[tic2tup]  Recall, tic2tup regular runner of active things")
        if 'direct_imports' in method:
            from plinka_boot import boot_core1
            boot_core1()
            logs+=['plinka_boot ran']

    for liner in logs:
        print ("[log] "+str(liner))

    if not logs:
        raise Exception("no logs")

    return


def dev1():
    print ("> [plinka] must always be running.  if it's not, spawn it.")
    print ("> [activity listener] must always be running.  if it's not, spawn it.")
    print ("> [tk echo] must always be running.  if it's not, spawn it.")

    run_sla_core1()

    return



if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()

print ("^^pre-tk")
print ("^^realize tk echo is tk_vworld.echo capability")

"""
"""
































































