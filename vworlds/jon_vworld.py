import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")

#0v1#  JC  Mar  3, 2023  Setup

'''
    JON
'''

def jon_clean_daily_runner():
    print ("Yes, run this daily")
    print ("[ ] ok to evolve into vworld")
    
    attention=[]
    attention+=['daily entrypoint']
    attention+=['pm phased release plan']  # DESIGN CONVERGENCE, PITCH
    attention+=['deep dive vworld']        # VERTICAL
    attention+=['index more']              # HORIZONTAL
    attention+=['formalize infrastructure']
    return

def jon_projects():
    ps=[]
    ps+=['tk_system.convergence']

    ps+=['infrastructure.tax_updates']
    ps+=['infrastructure.new_corp']    #? require tax doc?

    ps+=['twitter_search']
    ps+=['twitter_stream_archive']

    ps+=['tk.saas']
    ps+=['tk.saas.revenue']

    ps+=['tk.ui.spreadsheet_automation']

    ps+=['vworld.offer_email']
    ps+=['vworld.offer_chatskit']
    ps+=['vworld.ontarioplace']

    ps+=['esp32_lora']

    ps+=['']

    return


def jon_april():
    print ("Hello 2023_04_01")
    print ("Hello 2023_04_05")
    print ("Hello 2023_04_12")
    print ("Hello 2023_05_05")

    print ("[defined] [stream] is a collection of paths, campaigns, vworlds")
    print ("ie/  jon_stream can have unrelated or group related things")

    next_lines=[]
    next_lines+=['saas']
    next_lines+=['chatskit']
    next_lines+=['email_service']
    next_lines+=['iot']

    next_lines+=['USE TK']
    next_lines+=['CONVERGENCE (tk_vworld)']
    next_lines+=['capability statements (uners at tk_machine)']

    return




if __name__=='__main__':
    branches=['jon_clean_daily_runner']
    branches=['activity_stream_converged_into_human_viewable']
    branches=['jon_april']

    for b in branches:
        globals()[b]()
        
       



































































