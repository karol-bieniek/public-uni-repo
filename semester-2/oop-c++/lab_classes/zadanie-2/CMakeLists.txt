# cmake_minimum_required(VERSION 3.15)

# set(CMAKE_CXX_COMPILER "/usr/bin/g++")

# project("zadanie-2" LANGUAGES CXX)

# find_package(spdlog REQUIRED)
# add_executable(zadanie2)

# target_sources(zadanie2 PRIVATE src/ore.cpp src/mill.cpp main.cpp)
# target_compile_features(zadanie2 PRIVATE cxx_std_23)

# target_compile_options(zadanie2 PRIVATE -Wall -Wpedantic -Werror)
# target_link_libraries(zadanie2 PRIVATE spdlog::spdlog)

# enable_testing()
# add_subdirectory(tests)

#############################
# cmake_minimum_required(VERSION 3.15)
# set(CMAKE_CXX_COMPILER "/usr/bin/g++")
# project("zadanie-2" LANGUAGES CXX)

# set(CMAKE_CXX_STANDARD 23)
# set(CMAKE_CXX_STANDARD_REQUIRED ON)



# add_subdirectory(src)
# add_subdirectory(tests)  # <-- testy mają swój CMakeLists.txt
###################################
cmake_minimum_required(VERSION 3.15)
set(CMAKE_CXX_COMPILER "/usr/bin/g++")
project("zadanie-2" LANGUAGES CXX)


set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Downloading google test framework
include(FetchContent)
FetchContent_Declare(
        googletest
        URL https://github.com/google/googletest/archive/03597a01ee50ed33e9dfd640b249b4be3799d395.zip
        DOWNLOAD_EXTRACT_TIMESTAMP TRUE
)
FetchContent_MakeAvailable(googletest)

add_subdirectory(src)
add_subdirectory(tests)
