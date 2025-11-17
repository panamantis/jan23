import os,sys
import uuid
import re
import collections
import json
import random
import uuid
import requests

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")
from eccm import E_CCM

sys.path.insert(0,'c:/mods')
from mod_execute.mod_execute import The_Execute_Command

#0v1#  JC  May 19, 2023  Setup
print ("**MOVED TO TKS")

'''
    ALGCHAIN
    - access capability  (find-the-need-and-fill-it. supply/demand. marketplace)

'''

def SPAWN_EXE(script_name='eccm.py',ppath=LOCAL_PATH,check_if_running=True):
    spawned=False
    Exe=The_Execute_Command()
    if check_if_running:
        is_running=Exe.is_running(script_name,verbose=False)
        print ("[info] is_running: "+str(is_running))
    if not is_running or not check_if_running:
        cmd='python '+script_name
        Exe.execute(cmd,cwd=ppath,visible=True,background=True)
        spawned=True
    return

class THE_ALGCHAIN(E_CCM):
    def __init__(self, name='', id='',dd={},*args, **kwargs):
        super(THE_ALGCHAIN,self).__init__(name=name,id=id,dd=dd)
        self.pool={}  # uner pool
        self.needs={} # specific need pool
        self.ccms={}
        self.caps_registry={}

        ## algchain specific port?
        self.server['port']=5015

        return

    def register_CCM(self,CCM):
        ## Register CCM as an offerer
        # pointers, ids, object references, auto spawn
        # register as accessible by name
        # > do all accessible have to be registered??
        # > recall, a chef entrypoint

        self.ccms[CCM.id]=CCM
        return

    def register_capability_dict(self,capability={}):
        ## [ ] server side schema validation (see schema_validate_capability_registry)

        ## Map to id
        cap_id=capability['capability_name']
        self.caps_registry[cap_id]=capability
        print ("[debug] algchain size of registered capabilities: "+str(len(self.caps_registry)))
        return

    def needs_add(self,need_name=''):
        ## Various ways to add needs
        if need_name:
            self.needs[need_name]={}
        return

    def needs_remove(self,need_name=''):
        if need_name in self.needs:
            self.needs.pop(need_name)
        return

    def is_need(self,need_name=''):
        return need_name in self.needs


    def pool_add(self,dict={},items=[],the_type='default'):
        for item in items:
            print ("item> "+str(item))

            ## For now handle special types
            if item.get('exhaust',''):
                exhaust=item['exhaust']
                exhaust['kind']=the_type
                id=exhaust.pop('exhaust_id','')

                ## Add
                self.pool[id]=exhaust

        return

    def pool_remove(self,ids):
        # Remove records from pool dict
        for id in ids:
            self.pool.pop(id)
        return

    def filter_pool(self,kind='default',remove=False):
        remove_ids=[]
        filtered=[]
        for id in self.pool:
            if self.pool[id].get('kind','') == kind:
                filtered.append(self.pool[id])
                if remove:
                    remove_ids.append(id)
        if remove: self.pool_remove(remove_ids)
        return filtered

    def shutdown(self):
        return


    def enhanced_execution(self,*args,**kwargs):
        fulfillment_name=kwargs.get('fulfillment_name','')
        need=kwargs.get('need',{})
        if fulfillment_name:
            ## Check on fulfillment_name
            if fulfillment_name in self.caps_registry:
                print ("[debug] found fulfillment_name in registry")

                port='5002'
                is_alive=False
                if not is_alive:
                    #( checks if spawnable)
                    print ("** error on nested spawn -- think cause two flask instances in dev mode?")
                    print ("spawn for: "+str(fulfillment_name))
                    module='eccm.py '+str(port)
                    SPAWN_EXE(script_name=module,check_if_running=True)

                ## EXECUTE
                params={}
                params['hello']='world'
                r=requests.post('http://127.0.0.1:'+str(port)+'/run/ping',json=params)
                if not r:
                    raise Exception("Could not execute properly")


            else:
                print ("[debug] did not find fulfillment_name in registry: "+str(fulfillment_name))
                print ("[debug] names in registry: "+str(self.caps_registry.keys()))

        big_branches=[]
        big_branches+=['discover_service_access_point']
        big_branches+=['launch_service_access_point']
        big_branches+=['use_service_access_point']

        notes=[]
        notes+=['may be nested accessibility (hubs)']

        b=['import_execute_locally']
        b=['leverage_a_chef_waitress']
        b=['background_launch_api_listener_on_port']
        b=['check_for_accessible_api_endpoint']

        return



def dev_auto_launch_at_port():
    ## Recall TK FOREVER SERVICE IF NOT RUNNING
    #> preferred port?
    #> check on command line name?
    #> check if instance variable is set
    return

def dev_auto_ping_at_port():
    return

def auto_spawn_on_run():
    AC=THE_ALGCHAIN()
    AC.launch_as_endpoint()
    return

if __name__=='__main__':
    branches=['auto_spawn_on_run']
    for b in branches:
        globals()[b]()
        
       



































































