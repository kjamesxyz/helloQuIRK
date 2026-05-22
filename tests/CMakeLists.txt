# #############################################################
# You can add executables with the ADD_EXEC_AND_TEST macro. 
# The arguments are the name of the source file (without the
# .cpp suffix) and the project library. The executable will
# have the same filename but with the suffix .exe.
# -------------------------------------------------------------

ADD_EXEC_AND_TEST(TransientHeat2D ${${PROJECT_NAME}_LIBS})

ADD_EXEC_AND_TEST(LotkaVolterra2D ${${PROJECT_NAME}_LIBS})

ADD_EXEC_AND_TEST(VEHExampleTest ${${PROJECT_NAME}_LIBS})


# #############################################################
# You probably won't need to modify anything after this!
#
# DON'T CHANGE ANYTHING BELOW UNLESS YOU KNOW WHAT YOU'RE DOING
# #############################################################

# Tell CMake to look for headers in the source directory
INCLUDE_DIRECTORIES(${CMAKE_SOURCE_DIR}/src)

