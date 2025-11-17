import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
#sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  Apr  51, 2023  Setup


'''
    CUSTOM DOMAIN SOLICITATION PROJECT

- low impact
- trial customer tools
- revenue option
- chatbot option

'''

def creation_logic():
    # Use users' full name
    # Use users' just last name
    # Use username
    # Use username without numbers, underscores, 
    # Ask chatgpt for suggested domain based on username
    # Ask 3rd party service for suggestions
    # ? get user account info via std twitter call
    # ? get associated businesses with account

    ## JC:  sort by probability of good suggestion **but refine step!
    return
    
def ice_breaker_email():

    '''

    Hey!  Just curious if you wanted a more professional email account:
    Dave@xxx.com?

    The setup includes xx instructions/auto setup to leverage gmail backend.

    - Custom email mailbox
    - The setup leverage advanced spam filtering and security
    - Ownership is yours
    - You can use it for your business or personal use
    - Redirection ie/ to your main contact or linkedin page
    - Lowest cost

    Cost:
    - xx first year
    - xx following

    Addons:
    - Add a landing page
    - Advanced chatbot

    Click to buy now or respond for more info.


    Jon


    Click to unsubscribe
    
    '''
    return

def workflow_for_setup():
    #>> PDF instructions sent immediately via saleor recall!
    ## Namecheap domain+email purchase
    ## Redirection to website direction
    ## Send from gmail directions
    ## Renewal reminders option

    return

def to_research():

    modes=[]
    modes=['pay before, get automated solution']
    modes+=['pay after,  get bullet point steps']

    workflows=[]
    workflows+=['jon initial solicitation steps']
    workflows+=['abstract user']

    r=[]
    r+=['base cost']
    r+=['effort estimation']
    r+=['legal to email']
    r+=['suggest easy landingpage']
    r+=['payment + ownership handoff']

    tools=[]
    tools+=['email_send']
    tools+=['payment method']
    tools+=['alg_track_solicitation_funnel unsubscribes']
    tools+=['alg_track_solicitation_funnel input fullel (FSM of user)']

    recall=[]
    recall+=['your existing solicitation']
    recall+=['follow on sales: landingpage, chatbot, ']

    automation=[]
    automation+=['start with manual workflows']
    automation+=['auto namecheap adjustments']

    return



def dev1():
    return



if __name__=='__main__':
    branches=['dev1']
    for b in branches:
        globals()[b]()
        
       



































































