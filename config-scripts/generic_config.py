
import argparse
import sys
import os
import platform
from pathlib import Path


from steal_cmake_vars import stealOptions
from project_name import project_name



def isMac(): 
    return os.uname().sysname == 'Darwin'

class LocalSetup:
    def __init__(self, src_dir = None,
                       builds_subdir = None,
                       trilinos_root_dir = None,
                       trilinos_build = None):

        home = Path.home().__str__() + '/'

        self.src_dir = home + src_dir
        self.trilinos_root_dir = home + trilinos_root_dir  
        self.builds_subdir = builds_subdir
        self.trilinos_build = trilinos_build
        
        # Gather information about the Python setup
        #self.getPythonSetup()

    def getPythonSetup(self):
        # Find python information
        pass
        # self.python_prefix = sys.prefix 
        # pv = platform.python_version_tuple()
        # self.python_version = '{}.{}'.format(pv[0], pv[1])
        # self.Python3_ROOT_DIR = '{}/lib/python{}/site-packages/pybind11'.format(
        #     sys.prefix, self.python_version)



class ConfigManager:
    def __init__(self, localSetup):

        self._args = self._handleCmdLineArgs(localSetup)
        self._localSetup = localSetup
    
        self._trilinos_build = '{}/{}/{}'.format(
            self._args.trilinos_root,
            self._args.builds_subdir, 
            self._args.trilinos_build)

        self._varsToSteal = [
            'BUILD_SHARED_LIBS',
            'CMAKE_BUILD_TYPE',
            'CMAKE_SKIP_BUILD_RPATH',
            'CMAKE_BUILD_WITH_INSTALL_RPATH',
            'CMAKE_INSTALL_RPATH_USE_LINK_PATH',
            'CMAKE_CXX_COMPILER',
            'CMAKE_C_COMPILER',
            'CMAKE_Fortran_COMPILER',
            'CMAKE_CXX_FLAGS',
            'CMAKE_C_FLAGS',
            'CMAKE_Fortran_FLAGS',
            'TPL_ENABLE_MPI',
            'Sundance_ENABLE_SEACAS',
            'CMAKE_SHARED_LINKER_FLAGS',
            'TRILINOS_EXTRA_LINK_FLAGS'
       ]


        self._macosVarsToSteal = [
                'CMAKE_MACOSX_RPATH',
                'CMAKE_OSX_DEPLOYMENT_TARGET'
            ]

        

        self._cmakeOpts = self._getOpts()

        self._cmd = self._getCmd()

    def run(self):

        if self._args.dryrun:
            self._dryrun()
            sys.exit()
        else:
            os.system(self._cmd)


    def _handleCmdLineArgs(self, localSetup):

        parser = argparse.ArgumentParser(
            description="CMake driver for HelloSundance");
        
        cmdLineOptions = {
            '--prefix' : {
                'default' : '${PWD}',
                'help' : 
                    'Directory into which to install the build of {}.'.format(
                        project_name)
            },   
            '--trilinos_root' : {
                'default' : localSetup.trilinos_root_dir,
                'help' : 'Root directory for Trilinos installation.'
            },   
            '--trilinos_build' : {
                'default' : localSetup.trilinos_build,
                'help' : 'Build directory name for Trilinos installation.'
            },   
            '--builds_subdir' : {
                'default' : localSetup.builds_subdir,
                'help' : 'Subdirectory containing Trilinos builds.'
            },   
            '--src' : {
                'default' : localSetup.src_dir,
                'help' : 'Project source directory.'
            }
        }
        
        for key, val in cmdLineOptions.items():
            helpMe = "{} Default is `{}`".format(val['help'], val['default'])
            parser.add_argument(key, action='store', 
                                default = val['default'],
                                help = helpMe)
                
        parser.add_argument('--dryrun', action='store_true', default=False,
            help="If set, print the cmake command line that would be executed"
                " but don't run it.")

        args = parser.parse_args()

        return args
    
    def _getOpts(self):

        cmakeOpts = {}

        trilinosCache = self._trilinos_build + '/CMakeCache.txt'
        stolenOpts = stealOptions(trilinosCache, self._varsToSteal)
        if isMac():
            macOpts = stealOptions(trilinosCache, self._macosVarsToSteal)
            stolenOpts = stolenOpts | macOpts

        cmakeOpts.update({
            "TRILINOS_ROOT_DIR" : ("FILEPATH", self._trilinos_build)
            })

        cmakeOpts.update(stolenOpts)

        cmakeOpts.update( {
            # 'CMAKE_INSTALL_RPATH' : ("FILEPATH", '\"%s;%s;%s\"'
            #     % (self._args.prefix + '/python',
            #        self._args.prefix + '/lib', 
            #        self._trilinos_build + '/lib')),
            # "CMAKE_INSTALL_NAME_DIR" : ("FILEPATH", 
            #     self._args.prefix+'/lib'),
            # "CMAKE_INSTALL_PREFIX" : ("FILEPATH", 
            #     self._args.prefix),
            # "Python3_ROOT_DIR" : ("FILEPATH", 
            #     self._localSetup.Python3_ROOT_DIR)             
            'CMAKE_INSTALL_RPATH' : ("FILEPATH", '\"{};{};\"'.format
                (self._args.prefix + '/lib', 
                   self._trilinos_build + '/lib')),
            "CMAKE_INSTALL_NAME_DIR" : ("FILEPATH", 
                self._args.prefix+'/lib'),
            "CMAKE_INSTALL_PREFIX" : ("FILEPATH", 
                self._args.prefix)
        })

        return cmakeOpts

    def _getCmd(self):
        
        cmd = 'cmake -Wno-dev'

        for key in self._cmakeOpts.keys():
            val = self._cmakeOpts[key];
            cmd = cmd + " -D%s:%s=%s\\\n" % (key,  val[0], val[1])

        cmd = cmd + ' -S ' + self._args.src + ' -B .'

        return cmd

    def _dryrun(self):

        sep = '-' * 72
        print(sep)
        print('Options: ')
        print(sep)
        for key in self._cmakeOpts.keys():
            val = self._cmakeOpts[key]
            print('{:<}'.format(key))
            print('{}{:<9} {}\n'.format((' '*6),val[0], val[1]))
        print(sep)
        print("command is: \n", self._cmd)
        print(sep)



    
    

    


    
