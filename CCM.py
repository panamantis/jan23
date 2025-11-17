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


#0v3#  JC  Jun 10, 2023  Lives!  Though eccm has self_host()
#0v2#  JC  Mar 16, 2023  Decouple dict to self.dd
#0v1#  JC  Mar  2, 2023  Setup

'''
    CCM
'''

print ("[debug] **see eccm for self_host()")

class A_CCM(object):
    def __init__(self, name='', id='',dd={},*args, **kwargs):
        self.dd=dd
        self.id = id or dd.get('id','') or str(uuid.uuid1())
        if id and dd.get('id','') and not id == dd.get('id',''):
            print ("[error] id="+str(id)+" and global: "+str(dd.get('id',''))+" ** check dd={} is passed")
            raise Exception('id mismatch')
        self.dd['id']=self.id #Pass back

        self.dd.update(kwargs)
        self.dd['name']=name if name else dd.get('name','')


    def __str__(self):
        if self.dd.get('name',''):
            return self.dd['name']
        else:
            return self.id

    def __eq__(self, other):
        return self.id == other.id

    def __getitem__(self, key):
        if key in self.dd:
            return self.dd[key]
        else:
            return None

    # Dot notation
    def __getattr__(self, name):
        if name in self.dd:
            return self.dd[name]
        else:
            return None

# Ignore for now cause ie/ CCM.id
#    def __setattr__(self, name, value):
#        if name == 'dd':  #support for dd
#            self.__dict__[name] = value
#        else:
#            self.dd[name] = value

    def __setitem__(self, key, value):
        self.dd[key] = value
    
    def __contains__(self, item):
        return item in self.dd

    def dump(self):
        #[ ] check if json serializable
        #return json.dumps(s.dd, indent=4)
        return self.dd

    def set_need(self,need_dict):
        ## Do direct to dd when within methods
        if need_dict:
            if not self.dd.get('needs',None):
                self.dd['needs']=[] #As list since may not be dict/id

            ## ideally check id or make an obj
            if not need_dict in self.dd['needs']:
                self.dd['needs'].append(need_dict)
        return

    def remove_need(self,need_dict):
        ## Do direct to dd when within methods
        if need_dict:
            if self.dd.get('needs',None):
                if need_dict in self.dd['needs']:
                    self.dd['needs'].remove(need_dict)
                    print ("[debug] removed need")
        return


def dev1():
    CCM=A_CCM()

    return


if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































