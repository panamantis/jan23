import os,sys
import uuid
import re
import collections
import json
import random
import uuid
import requests

from flask import Flask,request
from flask import jsonify
from waitress import serve                #pip install waitress
from paste.translogger import TransLogger #pip install Paste

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

sys.path.insert(0,'c:/mods')
from mod_execute.mod_execute import The_Execute_Command


#0v1#  JC  May 25, 2023  Setup

#ok# '''
#ok#     FORMAL TKOS
#ok# '''
#ok# print ("** see TKS/* for more formalized")
#ok# print ("[x] reviewed this as convergence to PATH_USE...")
#ok# 
#ok# def SPAWN_EXE(script_name='eccm.py',ppath=LOCAL_PATH,check_if_running=True):
#ok#     print ("[spawn via script call ok but SELF/built-in spawn is better]")
#ok#     spawned=False
#ok#     Exe=The_Execute_Command()
#ok#     if check_if_running:
#ok#         is_running=Exe.is_running(script_name,verbose=False)
#ok#         print ("[info] is_running: "+str(is_running))
#ok#     if not is_running or not check_if_running:
#ok#         cmd='python '+script_name
#ok#         Exe.execute(cmd,cwd=ppath,visible=True,background=True)
#ok#         spawned=True
#ok#     return
#ok# 
#ok# 
#ok# def RUN_algchain_launch_as_a_service():
#ok#     module='e_algchain.py'
#ok#     SPAWN_EXE(module)
#ok#     return
#ok# 
#ok# 
#ok# def RUN_ccm_register_and_launch():
#ok#     # Assume algchain is running?
#ok#     port=5001
#ok# 
#ok#     if False:
#ok#         RUN_algchain_launch_as_a_service()
#ok# 
#ok#     ## Local ccm for init check
#ok#     if 'trial test endpoint' in []:
#ok#         from eccm import E_CCM
#ok#         CCM_B=E_CCM()
#ok#         is_set=CCM_B.set_port(port,check_available=False)
#ok# 
#ok#     ## 
#ok#     module='eccm.py '+str(port)
#ok#     SPAWN_EXE(module)
#ok# 
#ok#     return
#ok# 
#ok# def dev_get_sample_cap_reg():
#ok#     # schema tbd
#ok#     cap={}
#ok#     cap['is_listener']=True
#ok#     cap['is_manual_find']=False
#ok#     cap['capability_name']='ping_listener'
#ok#     cap['endpoint']='/ping'
#ok#     cap['parameters']={}
#ok# 
#ok#     ## Nest here cause pushed as json + kwargs
#ok#     cap_dict={}
#ok#     cap_dict['capability']=cap
#ok#     return cap_dict
#ok# 
#ok# def dev_get_sample_cap_need():
#ok#     need={}
#ok#     need['need_name']='ping_listener'
#ok# 
#ok#     need_dict={}
#ok#     need_dict['need']=need
#ok#     return need_dict
#ok# 
#ok# def schema_validate_capability_registry(reg):
#ok#     meta={}
#ok#     if not reg.get('capability',{}):
#ok#         meta['error']='capability is required'
#ok#         raise Exception(meta)
#ok# 
#ok#     #[ ] include parameters for how to launch endpoint
#ok# 
#ok#     return reg,meta
#ok# 
#ok# def algchain_push_capability_registry(reg):
#ok#     # Post to endpoint
#ok#     ## Request post reg data to endpoint
#ok#     if False:
#ok#         r=requests.post('http://127.0.0.1:5015/run/ping',json=reg)     #get_json()
#ok#     else:
#ok#         r=requests.post('http://127.0.0.1:5015/run/register_capability_dict',json=reg)     #get_json()
#ok# 
#ok#     #BAD# r=requests.post('http://127.0.0.1:5015/run/ping',data=reg) #form.to_dict
#ok#     print ("push capability RESPONSE: "+str(r))
#ok#     return
#ok# 
#ok# def RUN_ccm_creates_capability_registry_dict():
#ok#     #capex?
#ok#     print ("CCM_B perspective OR CAPEX perspective")
#ok#     print ("[ ] create, [ ] register, [ ] launch")
#ok# 
#ok#     ## Formalize
#ok#     reg=dev_get_sample_cap_reg()
#ok# 
#ok#     reg,meta=schema_validate_capability_registry(reg)
#ok# 
#ok#     ## Push to algchain
#ok#     algchain_push_capability_registry(reg)
#ok#     print ("[info] registered capability with algchain: "+str(reg))
#ok# 
#ok#     return
#ok# 
#ok# def RUN_profile_need_create_need_request():
#ok#     need=dev_get_sample_cap_need()
#ok#     return need
#ok# 
#ok# def RUN_capex_tkos_accepts_need_request_and_fulfills_via_algchain(need={}):
#ok# 
#ok#     ## ALGCHAIN HAS REGISTERED CAPABILITY
#ok#     #[ ] beware endpoint may not be running
#ok#     #[ ] capability should include how to launch endpoint
#ok# 
#ok#     print ("> capex reviews need?")
#ok#     print ("> matchmaker suggests target alg that will fulfill need")
#ok#     matchmaker_fulfillment_name='ping_listener'
#ok# 
#ok#     print ("[algchain fulfillment]")
#ok#     print ("> algchain accepts need, and suggested targets for fulfillment")
#ok# 
#ok#     print ("[algchain echo] need is: "+str(need))
#ok#     print ("[algchain echo] suggested fulfillment is: "+str(matchmaker_fulfillment_name))
#ok# 
#ok# 
#ok#     fulfill={}
#ok#     fulfill['need']=need
#ok#     fulfill['fulfillment_name']=matchmaker_fulfillment_name
#ok# 
#ok#     r=requests.post('http://127.0.0.1:5015/run/enhanced_execution',json=fulfill)
#ok# 
#ok#     print ("RE: "+str(r))
#ok# 
#ok#     return
#ok# 
#ok# 
#ok# def ENTRYPOINT_ccms_register_at_algchain_and_fulfill():
#ok#     #SPAWN_EXE()
#ok# 
#ok#     ## REGISTER CAPABILITY
#ok#     RUN_algchain_launch_as_a_service()
#ok#     RUN_ccm_creates_capability_registry_dict()
#ok# 
#ok#     ## FULFILL NEED
#ok#     need=RUN_profile_need_create_need_request()
#ok#     RUN_capex_tkos_accepts_need_request_and_fulfills_via_algchain(need=need)
#ok# 
#ok#     return
#ok# 
#ok# 
#ok# if __name__=='__main__':
#ok#     branches=['RUN_algchain_launch_as_a_service']
#ok#     branches=['RUN_ccm_register_and_launch']
#ok#     branches=['ENTRYPOINT_ccms_register_at_algchain_and_fulfill']
#ok# 
#ok#     for b in branches:
#ok#         globals()[b]()
#ok#         
       



































































