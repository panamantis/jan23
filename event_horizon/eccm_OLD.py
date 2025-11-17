import os,sys
import uuid
import re
import collections
import json
import random
import uuid
import requests


## pip install flask waitress paste
from flask import Flask,request,jsonify

from waitress import serve                #pip install waitress
from paste.translogger import TransLogger #pip install Paste
## Options for extra logging + control
#from waitress_support.waitress_helper import save_active_process
#from waitress_support.waitress_helper import BASE_WAITRESS_DIR
app=None
# Logging ok but requires extra to capture requests to stdout
logger=None


LOCAL_PATH = os.path.abspath(os.path.dirname(__file__))+"/"
sys.path.insert(0,LOCAL_PATH)
sys.path.insert(0,LOCAL_PATH+"../")


#0v3#  JC  Jun 15, 2023  Auto algchain register
#0v2#  JC  Jun 10, 2023  Lives!
#0v1#  JC  May 19, 2023  Setup

'''
    CCM
    - add self server option
'''

HOST_PORT=5000

class E_CCM(object):

    def __init__(self, name='', id='',dd={},*args, **kwargs):
        self.version=1
        self.id=id or str(uuid.uuid4())
        self.needs={}
        self.algs={}
        self.server={}

        self.init()
        return

    def init(self):
        global HOST_PORT
        self.server['host']='http://127.0.0.1'
        is_set=self.set_port(HOST_PORT)
        return

    def set_port(self,port,check_available=False):
        is_set=True
        self.server['port']=port
        return is_set

    def launch_as_endpoint(self):
        #[ ] control check if already running
        app = Flask(__name__)
        @app.route('/')
        def index():
            return self.ping()

        @app.route('/run/<path:dynamic_path>',methods=['GET','POST'])
        def run_handler(dynamic_path):
            if request.method == 'GET':
                query_params = request.args.to_dict()    #GET or request.method
            elif request.method == 'POST':
                query_params = request.form.to_dict() #requests data=
                if query_params:
                    print ("[] bug on nested forms: "+str(query_params))
                if not query_params:
                    query_params = request.get_json(force=True) #requests json=
            else:
                query_params = {}
            try: print ("[debug] run_handler got query_params: "+str(query_params))
            except:pass

            results={}
            try:
                #[ ] validate parameters accepted
                results['results']=getattr(self, dynamic_path)(**query_params)
                # If not dict or jsonify or?
            except Exception as e:
                print ("[warning at eccm] "+str(e))
                results['warning at eccm']=str(e)
                #results['results']=getattr(self, dynamic_path)(**query_params)
            return results

        try:server_port=self.server['port']
        except: server_port=HOST_PORT
        print ("[debug] serving on port: "+str(server_port))
        ## Beware flask debug can't spawn another flask debug
        if str(server_port)=='5015':
            debug=False #algchain debug False if going to spawn more flasks
        else:
            debug=True
        app.run(host='127.0.0.1',port=self.server['port'], debug=debug) #waitress option for threads

    def auto_register_to_algchain(self):
        #see PATH_REGISTER_CAP or e_capex
        results={}
        cap_dict=self.dump_cap_profile()
        print ("[debug] auto registering: "+str(cap_dict['capability']['capability_name']))

        # ALGCHAIN DETAILS (hardcode local for now)
        algchain_config={}
        algchain_config['port']=5015
        algchain_config['host']='http://127.0.0.1'
        endpoint=algchain_config['endpoint']=algchain_config['host']+':'+str(algchain_config['port'])+'/'
    
        eurl=endpoint+'run/register_capability_dict'  #function_name
        r=requests.post(eurl,data=json.dumps(cap_dict))
        if r.status_code==200:
            results=r.json()
            print ("[dev] auto registered!: ",results)
        return results

    def dump_cap_profile(self):
        #Hard code for now but ideally set by capex or similar
        cap={}
        cap['function_name']='alg_search_google'
        cap['capability_name']='alg_search_google'
        cap['sample_parameters']={'query':'Mayor of Toronto'}

        cap['host']=self.server['host'] #'127.0.0.1'
        cap['port']=self.server['port'] #'5000'
        cap['parameters']=['query']
        cap['capability_version']=1

        cap['sample_call']=cap['host']+":"+str(cap['port'])+"/run/"+cap['function_name']+"?query=Mayor of Toronto"
    
        cap_dict={}
        cap_dict['capability']=cap
        return cap_dict
    
    def ping(self,*args,**kwargs):
        if kwargs:
            print ("[debug] ping got kwargs: "+str(kwargs))
        if not hasattr(self,'ping_count'):
            self.ping_count=0
        self.ping_count+=1
        return self.ping_count

    def iter_algs(self):
        for alg_name in self.algs:
            yield alg_name
        return

    def iter_needs(self):
        for need_name in self.needs:
            yield need_name
        return

    def alg1_exhaust(self):
        ## Base algorithm for broadcasting status
        # Random uuid
        id=str(uuid.uuid4())
        #exhausts=[id]
        dd={}
        dd['exhaust']={}
        dd['exhaust']['exhaust_id']=id
        dd['exhaust']['ccm_id']=self.id
        dd['exhaust']['has_alg_names']=list(self.algs.keys())
        #tbd# dd['exhaust']['executed_alg_names']=[]
        return [dd]

    def shutdown(self):
        return


def dev1():
    CCM=E_CCM()
    return

"""
from flask import Flask

class MyClass:
    @classmethod
    def launch_flask_app(cls):
        app = Flask(__name__)
        
        @app.route('/')
        def index():
            return cls.my_method()
        
        app.run()
    
    @staticmethod
    def my_method():
        return "Hello, world!"

MyClass.launch_flask_app()

"""

def auto_launch_ccm_as_endpoint():
    #n(sys.argv) > 1:
    try:
        port=int(sys.argv[-1])
    except:
        port=5000
    print ("[debug] using port: "+str(port))
    CCM=E_CCM()
    CCM.set_port(port)
    CCM.launch_as_endpoint()
    return

if __name__=='__main__':
    branches=['dev1']
    branches=['auto_launch_ccm_as_endpoint']
    for b in branches:
        globals()[b]()
        
       






"""

def SEE_WAITRESS_run_as_server():
    global logger,app
    remove_move=okk
    #>> see waitress

    print ("Interesting if super class methods accessible via flask")

    ## Recall TK FOREVER SERVICE IF NOT RUNNING
    #> preferred port?
    #> check on command line name?
    #> check if instance variable is set
    #> check on super class name or instance name on command line
    #> recall, chef can run abritrary modules directly (chef exists etc)

    if 'do_logging' in []:
        logger = logging.getLogger('waitress')
        logger.setLevel(logging.INFO)

        ##Set logging file
        log_filename=BASE_WAITRESS_DIR+'/'+'waitress_'+str(iid)+'.log'
        handler = logging.FileHandler(log_filename)
        logger.addHandler(handler)


    app = Flask(__name__)

    # Route that allows get or post
    @app.route('/', methods=['GET', 'POST'])
    def hello():
        dd={'results':'Hello, world!'}
        return jsonify(dd)

    #http://127.0.0.1:5025/run/hello_world_function_no_parameters
    @app.route('/run/<function>')
    @app.route('/run/<library>/<function>')
    @app.route('/run/<library>/<function>/<path:args>')
    def run_library_function(library=None, function=None, args=[]):
        rr={}
        # Translate args to dictionary
        #[ ] accept json post data dict too
        kwargs={}
        for key, value in request.args.items():
            kwargs[key] = value
        if not library:
            rr['base_function']=function
        results=interface_handle_flask_process_request(rr,**kwargs)
        return jsonify(results)

    dd={}
    dd['script_name']=__file__
    dd['port']=8081
    dd['threads']=2

    print ("[info] try me at: http://127.0.0.1:"+str(dd['port'])+"/run/hello_world_function_no_parameters")

    serve(TransLogger(app, setup_console_handler=False),port=dd['port'],threads=dd['threads'])  

    return


"""


