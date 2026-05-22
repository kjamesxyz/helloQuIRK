# CMake generated Testfile for 
# Source directory: /home/kjames13/Code/helloQuIRK/tests
# Build directory: /home/kjames13/Code/helloQuIRK/BUILDS/OPT/tests
# 
# This file includes the relevant testing commands required for 
# testing this directory and lists subdirectories to be tested as well.
add_test([=[TransientHeat2D]=] "TransientHeat2D.exe")
set_tests_properties([=[TransientHeat2D]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kjames13/Code/helloQuIRK/cmake/CMakeHelpers.cmake;54;ADD_TEST;/home/kjames13/Code/helloQuIRK/tests/CMakeLists.txt;8;ADD_EXEC_AND_TEST;/home/kjames13/Code/helloQuIRK/tests/CMakeLists.txt;0;")
add_test([=[LotkaVolterra2D]=] "LotkaVolterra2D.exe")
set_tests_properties([=[LotkaVolterra2D]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kjames13/Code/helloQuIRK/cmake/CMakeHelpers.cmake;54;ADD_TEST;/home/kjames13/Code/helloQuIRK/tests/CMakeLists.txt;10;ADD_EXEC_AND_TEST;/home/kjames13/Code/helloQuIRK/tests/CMakeLists.txt;0;")
add_test([=[VEHExampleTest]=] "VEHExampleTest.exe")
set_tests_properties([=[VEHExampleTest]=] PROPERTIES  _BACKTRACE_TRIPLES "/home/kjames13/Code/helloQuIRK/cmake/CMakeHelpers.cmake;54;ADD_TEST;/home/kjames13/Code/helloQuIRK/tests/CMakeLists.txt;12;ADD_EXEC_AND_TEST;/home/kjames13/Code/helloQuIRK/tests/CMakeLists.txt;0;")
