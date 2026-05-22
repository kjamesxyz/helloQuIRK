#!/usr/bin/env python3
from project_name import project_name
from generic_config import ConfigManager, LocalSetup

# ---------------------------------------------------------------------
# If this is for a project I'm likely to work on, please don't change 
# this file. Instead, if you want to use directory layouts other than
# those below, leave krlong_config.py in place and copy it to
# a new file your_name_config.py, then change that file as you like. 
# ---------------------------------------------------------------------

# Set directory names relative to ${HOME} on your system. These are
# the names I usually use; feel free to copy this file to make your 
# own configuration script and change them there. 
my_src_dir = 'Projects/'+project_name 
my_trilinos_root_dir = 'Code/TTUTrilinos'

# Set default subdirectory names for build. These are
# the names I usually use; feel free to copy this file to make your 
# own configuration script and change them there. 
my_builds_subdir = 'BUILDS'
my_trilinos_build = 'CLANG-OPT'

# #####################################################################
# You probably won't need to change anything after this 
# #####################################################################

# Create a LocalSetup object. Your choice of src_dir and 
# trilinos_root_dir can be overridden by command line arguments. 
mySetup = LocalSetup(src_dir = my_src_dir, 
                     builds_subdir = my_builds_subdir,
                     trilinos_root_dir = my_trilinos_root_dir,
										 trilinos_build = my_trilinos_build
										 )

# Run the generic configureCMake function using the local setup. 
config = ConfigManager(mySetup) 
config.run()     




