# HelloSundance

HelloSundance is a project that can be used as a template for a project that uses the Sundance finite element library in TTUTrilinos. It's set up for easy configuration using CMake variables from an installation of TTUTrilinos. 

- [Collect information about your TTUTrilinos installation](#AboutTrilinos)

- [Install HelloSundance as a project](#InstallAsProj). It's a good idea to do this before trying to build a project using HelloSundance as a template. 

- [Install a project with HelloSundance as a template](#InstallAsProj)

## Collect information about your TTUTrilinos installation {#AboutTrilinos}

This document assumes you've already built and installed TTUTrilinos. For HelloSundance to find the TTUTrilinos installation, it needs to know where to find TTUTrilinos. On our systems, we usually put the TTUTrilinos source into `~Code/TTUTrilinos` and install TTUTrlinos into `~/Code/TTUTrilinos/BUILDS/BUILD_NAME`, where `BUILD_NAME` is a descriptive name such as `CLANG-OPT` or `GCC-MPI-DEBUG` indicating the choice of compiler, opt/debug settings, serial/parallel settings, and so on used in that build. 

We think of a path such as `~/Code/TTUTrilinos/BUILDS/CLANG-OPT` as composed of three parts:

1. A root. In the example, the root is `~/Code/TTUTrilinos`.
2. A builds subdirectory. In the example, the builds subdirectory is `BUILDS`.
3. A build. In the example, the build is `CLANG-OPT`.




## Install HelloSundance as a project {#InstallAsProj}

We'll first show how to build HelloSundance as is, then describe what you'll need to do to use it as a template for another project.

### Clone HelloSundance from the source repository 

- Choose a location into which you want to clone the HelloSundance source code from GitHub. For example, `~/Projects`. Go to that directory. 
  - `$> cd ~/Projects`
- Clone HelloSundance from github. 
  - `$> git clone git@github.com:krlong014/HelloSundance.git`

### Set up the project directory for installation

Go into the HelloSundance directory, and make a subdirectory that will contain your builds; assume you choose to call it `BUILDS`. Then make a build directory for the intended installation (for example, `CLANG-OPT`) and go there. 
```
$> cd HelloSundance
$> mkdir BUILDS
$> cd BUILDS
$> mkdir CLANG-OPT
$> cd CLANG-OPT
```
Alternatively, you can build both subdirectories at once:
```
$> cd HelloSundance
$> mkdir -p BUILDS/CLANG-OPT
$> cd BUILDS/CLANG-OPT
```

### Configure, build, and install

#### Run the configuration script

The next step is to run CMake to configure your project for building. CMake takes many options to specify the type of build, the toolchain, the external libraries, etc. HelloSundance simplifies all that by borrowing most of the configuration information from TTUTrilinos. This configuration procedure is driven by a python script, `krlong_config.py`, located in the `config-scripts` subdirectory of HelloSundance. 

1. Go into the directory you've set up for installation. For example,
    ```
    $> cd ~/Projects/HelloSundance/BUILDS/CLANG-OPT
    ```
2. To see the command-line options, run the configuration script with the `--help` option:
    ```
    $> python3 ../../config-scripts/krlong_config.py --help
    ```
3. When ready, run the script with options set according to your build setup. If the TTUTrilinos installation is in my default `~/Code/TTUTrilinos/BUILDS/CLANG-OPT`, your project source is in `~/Projects/HelloSundance`, and you're installing to the `BUILDS/CLANG-OPT` subdirectory of the project directory, then run
    ```
    $> python3 ../../config-scripts/krlong_config.py
    ```
    to run CMake using the configuration options. 

*Note* You don't need to specify `--opt`, or compiler selection, compiler flags, etc. All that's inherited from the Trilinos build. 

##### Configuring using command-line options

Your TTUTrilinos setup might differ from my default. Suppose you've put TTUTrilinos in `~/Projects/FEM/TTUTrilinos`, and you've installed it into the subdirectory `MY-BUILDS/OPT`. Then you'd run
```
$> python3 ../../config-scripts/krlong_config.py --trilinos_root=Projects/FEM/TTUTrilinos --builds_subdir=MY-BUILDS --trilinos_build=OPT
```

#### Build, install, and test

Now use CMake directly to build and install.

1. Run `cmake` to build HelloSundance using however many performance cores you have: <br>
      (To find out how many cores you have (on a Mac), click the apple in the
      upper left, then About This Mac, then More Info..., then System Report...)
  ```
  $> cmake --build . -j[NUM_CORES]
  ```
  - To find the number of performance cores on your systems:
    - On a Mac: you can look for hardware information in "About this Mac", or if you prefer the command line, run
      ```
      $>  system_profiler SPHardwareDataType | grep "Cores"
      ```
    - On Linux, the command line hardware probes differ between distributions. Running  
      ```
      $>  cat /proc/cpuinfo
      ```
      should work almost everywhere. Depending on the distribution, you might also try `hwinfo` or `lscpu`.
      
2. Run `cmake` to install HelloSundance:
  ```
  $> cmake --install .
  ```
3. Test your build:
  ```
  $> ctest
  ```
  All tests should pass. 


## Install a project using HelloSundance as a template {#InstallAsTmpl}

Now that you've build HelloSundance, let's see how to use it as a template for a new project

[comment]: # (More complex code will need to go in src directory.)

[comment]: # (From our meeting on 11/18/25.)

1. In the GitHub HelloSundance repository, create a new repository with
      HelloSundance as a template: 
  - Select `Use this template`
  - `create a new repository`
  - Name your repository (`[ProjectName]`)
  - Choose visibility (e.g., Private)
  - Select `create repository`
2. Clone your new repository into your `Projects` directory. 
3. Now you'll need to change a few files:
  - Either at the command line or using an editor (such as VSCode or Kate) with a file manager,
    - Rename `[ProjectName]/src/HelloSundance.hpp` to `[ProjectName]/src/[ProjectName].hpp`
    - Rename `[ProjectName]/src/HelloSundance.hpp.in` to `[ProjectName]/src/[ProjectName].hpp.in`
    - Rename `[ProjectName]/src/HelloSundance.cpp` to `[ProjectName]/src/[ProjectName].cpp`
  - In `[ProjectName]/CMakeLists.txt`, use an editor to:
    - In line 2, change `SET(PROJECT_NAME, HelloSundance)` to `SET(PROJECT_NAME, [ProjectName])`
    - In line 4, change `SET(LIB_NAME, helloSundance)` to `SET(LIB_NAME, [libName])`, where `[libName]` is whatever you want to call the library you'll build with this project.
  - In `[ProjectName]/src/CMakeLists.txt`: use an editor to
    - change `HelloSundance.hpp` and `HelloSundance.cpp` to `[ProjectName].hpp` and `[ProjectName].cpp`
  - In `[ProjectName]/config-scripts/project_name.py`, use an editor to
    - change `project_name = 'HelloSundance'` to `project_name = '[ProjectName]'`
  - Developer TODO: write a script to automate all of this!
4. Follow the configure/build/install/test procedure you used to build `HelloSundance`, working within the new project directory. 

#### Add a new source file to be included in the project library. 

- In `[ProjectName]/tests` add a new .cpp file.
  - I added `VHTest.cpp`
- Update CMakeLists.txt to 
  - Open `[ProjectName]/tests/CMakeLists.txt`
  - Copy one of the `ADD_EXEC_AND_TEST` lines and change the filename to your file (`VHTest`). Note: Don't use the `.cpp` suffix here.
- Go through the configure/build/install cycle.
- Your new executable will be in `[Prefix]/tests/VHTest.exe`

#### Add a new source file to be included in the project library. 

- In `[ProjectName]/tests` add a new .cpp file.
  - I added `VHTest.cpp`
- Update CMakeLists.txt to 
  - Open `[ProjectName]/tests/CMakeLists.txt`
  - Copy one of the `ADD_EXEC_AND_TEST` lines and change the filename to your file (`VHTest`). Note: Don't use the `.cpp` suffix here.
- Go through the configure/build/install cycle.
- Your new executable will be in `[Prefix]/tests/VHTest.exe`
  
 
  

[comment]: # (does not generate exe of my file or run it with ctest)
