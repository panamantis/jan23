import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  Apr  2, 2023  Setup



'''

'''


def activity_stream_converged_into_human_viewable():
    print ("> Abstract metric count: 1")
    print ("> Cumulative CCMs indexed: 0")

    return


def capability_statements():
    print ("CORE: 0,2,3,4")
    print ("0)  INDEX THINGS")
    print ("1)  VWORLDS     ")
    print ("2)  CAPEX CYCLES")
    print ("3)  UX + BUSINESS")
    
    stmts=[]
    stmts+=['TruthKit is a framework for structured problem solving']
    stmts+=['Exchange capability units via the capability marketplace']
    stmts+=['Extend your capabilties via the algchain']

    stmts+=['CORE TECH:  vworld indexer']  #Boring but essential
    stmts+=['CORE TECH:  vworld']
    stmts+=['CORE TECH:  a ccm']
    stmts+=['CORE TECH:  CAPEX']
    stmts+=['CORE TECH:  ALGCHAIN']  #or capex.algchain since required
    stmts+=['CORE TECH:  TK API']

    stmts+=['CAPEX:  interfaces to algchain']
    stmts+=['CAPEX:  profiles capability']
    stmts+=['CAPEX:  alg matchmaker']

    ## VWORLDS to encapsulate circles-of-influence
    stmts+=['VWORLD PLINKA: entrypoints']
    stmts+=['VWORLD CASES:  case exercises']
    stmts+=['VWORLD CONVERGENCE:  embrace your past code']
    
    stmts+=['DATA.vworlds.index']
    stmts+=['DATA.ccms.index']  #Include uners (undefined)
    stmts+=['DATA.algs.index']
    stmts+=['GRAPH.concept_net']

    return


def dev1():
    return




if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































