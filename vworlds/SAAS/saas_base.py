import os,sys
import uuid
import re
import collections
import json
import random

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
#sys.path.insert(0,LOCAL_PATH+"../")


#0v1#  JC  Mar  11, 2023  Setup


'''
    SAAS
    - applied
'''

## Recall:  2-step, small bites, keep all in code.

print ("JC:  Be practical.  Always more capabilities to implement")
print ("JC:  Concrete short cycles with product deliverance")


def simplest_saas():
    print ("SAAS simple but [customized product]")
    print ("TK:  can help find target customer")
    print ("TK:  can help assemble product feature CAPABILITIES")
    print ("TK:  can help xxx (essentially ANY item but focus on best use")

    simp=[]
    simp+=['find_target']
    simp+=['create_product']
    simp+=['solicit_target']
    simp+=['product_used']
    simp+=['support_customer']

    simp+=['anticipate feedback']

    if 'anticipate feedback' in simp:
        print ("Make the active customer list (subset of jons' tasks)")

    return


def simulate_common_workflows():

    print ("PLINKA USER ENTRYPOINTS")

    workflows=[]
    workflows+=['jon manages anticipated customer feedback']

    workflows+=['new_customer_candidate']  #Landingpage
    workflows+=['customer_question']
    workflows+=['customer_uses_product_feature_1']
    workflows+=['customer_pays'] #revenue channel
    workflows+=['customer_signs_up']


    print ("PLINKA PRODUCT DEVELOPMENT")
    workflows+=['product_demo']
    workflows+=['product_stock']
    workflows+=['product_customized']
    workflows+=['product_useable_as_saas']
    workflows+=['product_qa']

    print ("PLINKA SUPPLY CHAIN") #* recall amazon auto supply chain
    workflows+=['fulfillment']

    print ("PLINKA IT")
    print ("PLINKA MARKETING")

    return

def draft_generic_saas():

    ss=[]
    ss+=['']
    print ("SAAS VWORLD!")


    ## Start w/ dict ala field updates simplification
    saas={}

    saas['plinka (entries)']=''

    ## MARKETING
    saas['product_offering']=''
    saas['sales_channel']=''
    saas['target_customers']=''
    saas['a_customer']=''
    saas['landingpage']=''
    saas['customer_support']=''
    saas['service_level_agreement']=''
    
    ## TECH
    #* embrace abstract hierarchies (scope)
    saas['TKAPI']=''      #support
    saas['codebase']=''
    saas['server']=''
    saas['database']=''
    saas['crm.wagtail']=''

    #** see bhat facets of a sustainable business
    saas['business.revenue']=''
    saas['kaizen']=''


    return


if __name__=='__main__':
    branches=['draft_generic_saas']
    for b in branches:
        globals()[b]()
        
       



































































