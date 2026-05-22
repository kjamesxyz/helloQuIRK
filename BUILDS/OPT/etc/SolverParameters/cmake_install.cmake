# Install script for directory: /home/kjames13/Code/helloQuIRK/etc/SolverParameters

# Set the install prefix
if(NOT DEFINED CMAKE_INSTALL_PREFIX)
  set(CMAKE_INSTALL_PREFIX "/home/kjames13/Code/helloQuIRK/BUILDS/OPT")
endif()
string(REGEX REPLACE "/$" "" CMAKE_INSTALL_PREFIX "${CMAKE_INSTALL_PREFIX}")

# Set the install configuration name.
if(NOT DEFINED CMAKE_INSTALL_CONFIG_NAME)
  if(BUILD_TYPE)
    string(REGEX REPLACE "^[^A-Za-z0-9_]+" ""
           CMAKE_INSTALL_CONFIG_NAME "${BUILD_TYPE}")
  else()
    set(CMAKE_INSTALL_CONFIG_NAME "RELEASE")
  endif()
  message(STATUS "Install configuration: \"${CMAKE_INSTALL_CONFIG_NAME}\"")
endif()

# Set the component getting installed.
if(NOT CMAKE_INSTALL_COMPONENT)
  if(COMPONENT)
    message(STATUS "Install component: \"${COMPONENT}\"")
    set(CMAKE_INSTALL_COMPONENT "${COMPONENT}")
  else()
    set(CMAKE_INSTALL_COMPONENT)
  endif()
endif()

# Install shared libraries without execute permission?
if(NOT DEFINED CMAKE_INSTALL_SO_NO_EXE)
  set(CMAKE_INSTALL_SO_NO_EXE "1")
endif()

# Is this installation the result of a crosscompile?
if(NOT DEFINED CMAKE_CROSSCOMPILING)
  set(CMAKE_CROSSCOMPILING "FALSE")
endif()

# Set default install directory permissions.
if(NOT DEFINED CMAKE_OBJDUMP)
  set(CMAKE_OBJDUMP "/usr/bin/objdump")
endif()

if(CMAKE_INSTALL_COMPONENT STREQUAL "Unspecified" OR NOT CMAKE_INSTALL_COMPONENT)
  file(INSTALL DESTINATION "${CMAKE_INSTALL_PREFIX}/tests" TYPE FILE FILES
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/amesos.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/anasazi-ml.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/aztec-ifpack.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/aztec-ml.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/aztec-native.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/aztec.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/belos-ifpack.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/belos-ml.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/bicgstab.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/gmres.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/ifpackParams.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/mlParams.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/nox-amesos.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/nox-aztec-ml.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/nox-aztec.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/nox-belos-ifpack.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/nox-newton.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/nox.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/pcd-outer-belos.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/playa-newton-amesos.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/playa-newton-armijo.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/poissonParams.xml"
    "/home/kjames13/Code/helloQuIRK/etc/SolverParameters/userPrecParams.xml"
    )
endif()

