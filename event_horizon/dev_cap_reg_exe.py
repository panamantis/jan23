import os,sys
import uuid
import re
import collections
import json
import random
import uuid

from flask import Flask,request
from flask import jsonify
from waitress import serve                #pip install waitress
from paste.translogger import TransLogger #pip install Paste

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  May 25, 2023  Setup

'''
    DEV EXERCISE
'''
#OK# 
#OK# print ("ECHO CAPABILITY THAT YOU'RE TRIALING")
#OK# print ("MODULES> ccm, capex, ?algchain")
#OK# print ("METHODS> register, spawn, execute")
#OK# 
#OK# print ("[ ] this needs to converge back to event entrypoint or at least formal")
#OK# 
#OK# class Sample_CCM(object):
#OK#     def __init__(self):
#OK#         self.server={}
#OK#         self.server['port']=5000
#OK#         self.server['host']='http://127.0.0.1'
#OK#         return
#OK# 
#OK#     def launch_flask_app(self):
#OK#         app = Flask(__name__)
#OK#         
#OK#         @app.route('/')
#OK#         def index():
#OK#             return self.my_method()
#OK# 
#OK#         @app.route('/run/<path:dynamic_path>')
#OK#         def run_handler(dynamic_path):
#OK#             #param1 = request.args.get('param1', 'default')
#OK#             query_params = request.args.to_dict()
#OK#             try:
#OK#                 results=getattr(self, dynamic_path)(**query_params)
#OK#             except Exception as e:
#OK#                 print ("[warning] "+str(e))
#OK#                 results={}
#OK#             return results
#OK# 
#OK#         try:server_port=self.server['port']
#OK#         except: server_port=5000
#OK#         app.run(port=self.server['port'], debug=True, threads=1) #waitress option
#OK#     
#OK#     def my_method(self):
#OK#         return "Hello, world!"
#OK# 
#OK#     def dynamic_flask(self,param1='default'):
#OK#         return "Hello, world! "+str(param1)
#OK# 
#OK# 
#OK# def dev_sample_capex(CCM):
#OK#     print ("CAPEX where capability is registered and executed")
#OK#     cap={}
#OK# 
#OK#     cap['server_port']=CCM.server['port']
#OK#     cap['server_host']=CCM.server['host']
#OK# 
#OK#     return cap
#OK# 
#OK# def dev_algchain_calls_ccm(cap,request):
#OK#     print ("Resolve exe (local, remote api, spawn, etc)")
#OK#     response={}
#OK#     return response
#OK# 
#OK# def dev1():
#OK#     print ("FROM PERSPECTIVE OF CCM OFFERER")
#OK# 
#OK#     print ("> register capability (~discover)")
#OK#     print ("> execute  capability            ")
#OK# 
#OK#     b=[]
#OK#     b+=['register_capability']
#OK#     b+=['register.spawn_capability']
#OK#     b+=['execute_capability']
#OK# 
#OK#     CCM=Sample_CCM()
#OK# 
#OK#     caps=[]
#OK# 
#OK#     if 'register_capability' in b:
#OK# 
#OK#         # schema tbd
#OK#         cap={}
#OK#         cap['is_listener']=True
#OK#         cap['is_manual_find']=False
#OK#         cap['capability_name']='ping_listener'
#OK#         cap['endpoint']='/ping'
#OK#         cap['parameters']={}
#OK# 
#OK#         print ("Recall chef or waitress can run directly")
#OK#         print ("[ ] write registry record to file/screen/algchain")
#OK#         print ("[ ] auto spawn listener (vs manual)")
#OK# 
#OK#         cap2=dev_sample_capex(CCM)
#OK#         cap.update(cap2)
#OK# 
#OK#         caps+=[cap]
#OK# 
#OK#         print ("[capability registered]: "+str(cap))
#OK# 
#OK# 
#OK#     if 'register.spawn_capability' in b: 
#OK#         #auto_spawn_class(commit=False)
#OK#         auto_spawn_class(commit=True)
#OK# 
#OK# 
#OK#     if 'execute_capability' in b:
#OK#         print ("CCM needer request via algchain")
#OK#         print ("algchain routes [request] to [registered ccm]")
#OK#         print ("execution (happens where??) here for now and respond")
#OK#         print ("USE capability registry card to find, call, respond")
#OK# 
#OK#         request_dict={}
#OK#         request_dict['comment']='Run ping on CCM'
#OK# 
#OK#         # algchain matches
#OK#         #- from request to registered ccm
#OK#         algchain_hardcoded_target_ccm_alg='ping_listener'
#OK#         #- algchain calls registered ccm
#OK# 
#OK#         response_dict={}
#OK#         for cap in caps:
#OK#             if cap.get('capability_name')==algchain_hardcoded_target_ccm_alg:
#OK#                 response=dev_algchain_calls_ccm(cap,request_dict)
#OK#                 response_dict.update(response)
#OK# 
#OK#         print ("Done got response: "+str(response_dict))
#OK# 
#OK# 
#OK#     return
#OK# 
#OK# 
#OK# def auto_spawn_class(commit=True):
#OK#     CCM=Sample_CCM()
#OK# 
#OK#     if commit:
#OK#         CCM.launch_flask_app()
#OK# 
#OK#     return

if __name__=='__main__':
    branches=['auto_spawn_class']
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































