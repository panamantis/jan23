import os,sys
import re
import ssl
import logging
import datetime
import codecs
import json

from flask import Flask,request
from flask import jsonify

from waitress import serve                #pip install waitress
from paste.translogger import TransLogger #pip install Paste

LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)


#0v1# JC  May  3, 2023  LISTEN TO ALL

###############################
#   ACTIVITY LISTENER
#- see eccm too
###############################

logger = logging.getLogger('waitress')
logger.setLevel(logging.INFO)
app = Flask(__name__)

def save_request(dd):
    filename=LOCAL_PATH+'activity_storage/activity_listener.log'
    try: fp=codecs.open(filename,'a','utf-8',errors='ignore')
    except: fp=codecs.open(filename,'w','utf-8',errors='ignore')
    fp.write(json.dumps(dd)+'\n')
    fp.close()
    return

# Route that allows get or post
@app.route('/', methods=['GET', 'POST'])
def hello():
    dd={}
    # Serialize request
    dd['method']=request.method
    dd['path']=path
    dd['headers']=dict(request.headers)
    dd['remote_addr']=request.remote_addr
    dd['remote_user']=request.remote_user
    dd['host']=request.host
    dd['host_url']=request.host_url
    dd['url']=request.url
    dd['base_url']=request.base_url
    dd['url_root']=request.url_root
    dd['script_root']=request.script_root
    dd['the_date']=str(datetime.datetime.now())
    save_request(dd)

    dd={'results':'Hello, world!'}
    return jsonify(dd)

#http://127.0.0.1:5025/run/hello_world_function_no_parameters
@app.route('/<path:args>')
def listen_to_all(path=None,args=[], methods=['GET','POST']):
    rr={}
    kwargs={}
    for key, value in request.args.items():
        kwargs[key] = value

    dd={}
    # Serialize request
    dd['method']=request.method
    dd['path']=path
    dd['headers']=dict(request.headers)
    dd['remote_addr']=request.remote_addr
    dd['remote_user']=request.remote_user
    dd['host']=request.host
    dd['host_url']=request.host_url
    dd['url']=request.url
    dd['base_url']=request.base_url
    dd['url_root']=request.url_root
    dd['script_root']=request.script_root
#optional#    dd['environ']=str(dict(request.environ))

    dd['kwargs']=kwargs
    dd['the_date']=str(datetime.datetime.now())

    print ("[debug] echo date: "+dd['the_date'])

    save_request(dd)

    results={}
    return jsonify(results)



if __name__ == '__main__':
    #serve(app, host='0.0.0.0', port=8081, threads=4) 
    dd={}
    dd['script_name']=__file__
    dd['port']=8081
    dd['threads']=2

    ## Save
    iid='local'
    #log_filename=BASE_WAITRESS_DIR+'/'+'waitress_'+str(iid)+'.log'
    log_filename=LOCAL_PATH+'waitress_'+str(iid)+'.log'
    handler = logging.FileHandler(log_filename)
    logger.addHandler(handler)
    print ("[debug] logging to file: "+log_filename)
    print ("[info] try me at: http://127.0.0.1:"+str(dd['port'])+"/run/hello_world_function_no_parameters")
    serve(TransLogger(app, setup_console_handler=False),port=dd['port'],threads=dd['threads'])  
