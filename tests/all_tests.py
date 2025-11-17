import os
import sys
import re

import glob
import unittest


LOCAL_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '.'))+"/"
sys.path.insert(0,LOCAL_PATH)

# Include system base path for regular imports
sys.path.insert(0,LOCAL_PATH+"../")


#0v1# JC  Mar 14, 2023  

#REF:  https://stackoverflow.com/questions/1896918/running-unittest-with-typical-test-directory-structure


#[ ] auto discover option too
HARD_CODE_TEST_DIRS=['./tests']


def create_test_suite(relative_dirs=[]):
    global HARD_CODE_TEST_DIRS
    #test_file_strings = glob.glob(relative_dir+'/test_*.py')

    test_file_strings=[]
    
    relative_dirs+=HARD_CODE_TEST_DIRS

    if relative_dirs:
        for relative_dir in relative_dirs:
            # Include direct and base relatives (see path.insert)
            relative_dir=relative_dir
            test_file_strings += glob.glob(relative_dir+'/test_*.py')

            test_file_strings += glob.glob('../'+relative_dir+'/test_*.py')
    else:
        test_file_strings += glob.glob('test_*.py')
    
    #print ("[debug] test_file_strings: "+str(test_file_strings))

    suites=[]
    for file_string in test_file_strings:
        file_string=file_string[:-3]
        file_string=re.sub(r'[\\\/]','.',file_string)

        file_string=re.sub(r'^\.+','',file_string) #remove leading dots (assume LOCAL_PATH resolves)

        print ("[test_info] using test at: "+str(file_string)+".py")
        suite=unittest.defaultTestLoader.loadTestsFromName(file_string)
        suites+=[suite]
    testSuite = unittest.TestSuite(suites)
    return testSuite


def dev_run_tests_locally():
    testSuite = create_test_suite(relative_dirs=[])
    text_runner = unittest.TextTestRunner().run(testSuite)
    return


if __name__=='__main__':
    branches=['dev_run_tests_locally']
    for b in branches:
        globals()[b]()






        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
