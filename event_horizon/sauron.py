import os,sys
import uuid
import re
import collections
import json
import random
import uuid

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")
from eccm import E_CCM

#0v1#  JC  May 30, 2023  Setup


'''
    SAURON
    - is a CCM
    - is a self administrator of the TK system
'''

class The_Sauron(E_CCM):
    def __init__(self, name='', id='',dd={},*args, **kwargs):
        super(The_Sauron,self).__init__(name=name,id=id,dd=dd)
        return

    def init(self):
        #self.needs['layer1']=['broadcast','listen','respond']
        #self.algs['layer1']=self.layer1
        return

def run_existing_plinka_entrypoints():
    print ("> EVENT_ENTRYPOINT")
    return


def enter_top_sauron():
    print ("If Sauron isn't running then the system is down.")

    Sauron=The_Sauron()

    b=[]

    if 'run_existing_plinka_entrypoints' in b:
        run_existing_plinka_entrypoints()

    if 'launch_event_horizon' in b:
        print ("[launch_event_horizon]")
        print ("> event_horizen EVENT_ENTRYPOINT demos basic listening of event_horizon")
        #** not necessarily full TKOS
        from EVENT_ENTRYPOINT import event_horizon_entrypoin
        event_horizon_entrypoint()

    if 'launch_a_ccm' in b:
        CCM=E_CCM()
        CCM.launch_as_endpoint()

    if 'self_launch_sauron' in b:
        print ("[self_launch_sauron]")
        Sauron.launch_as_endpoint()

    if 'do_TKOS_cycle_includes_algchain' in b:
        print ("See CAP_REG_EXE (was dev_cap_reg_exe)")
        from CAP_REG_EXE import ENTRYPOINT_ccms_register_at_algchain_and_fulfill
        ENTRYPOINT_ccms_register_at_algchain_and_fulfill()

    if 'simulate_external_user_via_tkapi' in b:
        pass

    Sauron.shutdown()

    print ("> now go to tkapi")
    return


if __name__=='__main__':
    branches=['enter_top_sauron']
    for b in branches:
        globals()[b]()
        
       



































































