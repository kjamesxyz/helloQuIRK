# ##################################################################
# This is where you add header (.hpp) and source (.cpp) files. 
# You can order the lists however you like; I usually list them 
# in alphabetical order but that's not necessary.  
# ------------------------------------------------------------------
# cmake_minimum_required(VERSION 3.15) #required min version number
# project(QuIRK VERSION 0.4.0 LANGUAGES CXX) #defining name of project, version #, and native C languages (CXX=C++)

# List any header files needed for your library
SET(HEADERS
		helloQuIRK.hpp
    VEHExampleSrc.hpp
  )

# List any source files needed for your library
SET(SOURCES
		helloQuIRK.cpp
    VEHExampleSrc.cpp
  )

include_directories(${CMAKE_SOURCE_DIR}/QuIRK)

# ##################################################################
# ##################################################################
# DON'T CHANGE ANYTHING BELOW UNLESS YOU KNOW WHAT YOU'RE DOING
# ------------------------------------------------------------------
#
# You probably won't need to modify anything after this!
#
# DON'T CHANGE ANYTHING BELOW UNLESS YOU KNOW WHAT YOU'RE DOING
# #################################################################

# Tell CMake to look for headers in the source directory
INCLUDE_DIRECTORIES(${CMAKE_SOURCE_DIR}/src)

# Tell CMake to build ${LIB_NAME} as a shared library 
# using the sources listed above
MESSAGE(STATUS "Adding library ${LIB_NAME}")
ADD_LIBRARY(${LIB_NAME} SHARED ${SOURCES})

# Tell CMake to install the library into the 
# lib directory in the build directory
INSTALL(TARGETS ${LIB_NAME} LIBRARY DESTINATION lib)

# Tell CMake to install the headers into the 
# include directory in the build directory
INSTALL(FILES ${HEADERS} DESTINATION include)
