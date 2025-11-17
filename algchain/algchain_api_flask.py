import os,sys
import uuid
import re
import collections
import json
import random

from flask import Flask, request, Response, jsonify, send_file
from flask_cors import CORS

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"

sys.path.insert(0,LOCAL_PATH)
from AN_ALG import ALG_HELPER
sys.path.insert(0,LOCAL_PATH+"../")

from algchain_api import ALGCHAIN_API_HELPER

app = Flask(__name__)
#CORS(app) 

#0v1#  JC  Apr  5, 2023  Setup


'''
    ALGCHAIN API FLASK
'''
## NOTES:
#- does not work on root tk.com/?question
#- http://127.0.0.1:5005/my?question=Tallest%20building

ALGCHAIN=ALGCHAIN_API_HELPER()  #Auto loads all apis

@app.route('/<path:path>', methods=['POST','GET'])
def handle_all(path):
    global ALGCHAIN
    
    params={}
    params2={}
    params=request.args.to_dict() #won't work on root tk.com/?question

    print ("GOT PATH: "+str(path))
    print ("GOT params: "+str(params))
    
    results={}

    # Mini capex
    cap=ALGCHAIN.capex_match_params2method(params)
    ## Look for specific match here or later?
    if cap:
        results,meta=ALGCHAIN.generic_call(cap['api_name'],cap['api_method'],cap['api_input'])
    else:
        results['error']="No capex match found"

    return jsonify(results)


def dev1():
    return


if __name__ == '__main__':
    # debug false cause large load
    PORT=5005
    app.run(host='0.0.0.0', port=PORT, debug=True)
               
       



































































