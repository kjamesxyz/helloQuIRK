# ##################################################################
# This is where you add header (.hpp) and source (.cpp) files. 
# You can order the lists however you like; I usually list them 
# in alphabetical order but that's not necessary.  
# ------------------------------------------------------------------

# List any header files needed for your library
SET(HEADERS
		HelloSundance.hpp
    VEHExampleSrc.hpp
  )

# List any source files needed for your library
SET(SOURCES
		HelloSundance.cpp
    VEHExampleSrc.cpp
  )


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
