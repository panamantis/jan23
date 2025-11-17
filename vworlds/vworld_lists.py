import os,sys
import uuid
import re
import collections
import json
import random
from __builtin__ import True

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

from VWORLD import A_VWORLD
from VWORLD import VWORLD_ADMIN
from CCM import A_CCM


#0v1#  JC  Mar 23, 2023  Setup


'''
    VWORLD LIST
    - or ideally these are in a database or own codebase

'''


def alg_list_vworlds():
    VS=VWORLD_ADMIN()

    for vworld_id in VS.iter_vworlds():
        print ("> vworld: "+str(vworld_id))

    return


def list_of_active_projects():
    ap=[]
    ap+=['saas']
    ap+=['wagtail_chatskit']

    return

def list_of_interesting_projects():
    pp=[]
    pp+=['greenbelt']  #satellite?
    pp+=['ontario_place_therme']

    return

def demo_vworld_item_create():
    if False:
        group=[]
        vworld_id='test2'
        VWORLD=A_VWORLD(id=vworld_id)
        CCM=A_CCM(usenet='vworlds.projects.saas')
        group+=[CCM]
        CCM=A_CCM(usenet='vworlds.projects.saas.wagtail')
        group+=[CCM]
        CCM=A_CCM(usenet='target_customers.google_business.iter_businesses')
        group+=[CCM]
        VWORLD.add_ccms(group)
        VA.save_VWORLD(VWORLD)
    return

def dev1():
    ss=[]
    ss+=['plinko_entry']
    ss+=['growth via tk machine']
    ss+=['case_focused (vworld)']
    ss+=['daily_incremental (regular tasks as ccm needs in space)']

    #CCM=A_CCM(usenet='target_customers.google_business.iter_businnesses')
    ss+=['target_customers.google_business.iter_businnesses']


    ## ADMIN VWORLDS
    vworlds=[]
    vworlds+=['self convergence']
    vworlds+=['project.saas']
    vworlds+=['project.saas.wagtail']


    ss+=['']
    ss+=['']
    ss+=['']

    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































