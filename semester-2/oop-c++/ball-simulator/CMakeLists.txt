cmake_minimum_required(VERSION 3.15)
set(CMAKE_CXX_COMPILER "/usr/bin/g++")
project("BallSimulator" LANGUAGES CXX)


set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)


# Downloading google test framework
include(FetchContent)
FetchContent_Declare(
       googletest
       URL https://github.com/google/googletest/archive/03597a01ee50ed33e9dfd640b249b4be3799d395.zip
       DOWNLOAD_EXTRACT_TIMESTAMP TRUE
)
FetchContent_MakeAvailable(googletest)

enable_testing()

add_subdirectory(src)
add_subdirectory(tests)

target_compile_definitions(BallSimulator PRIVATE PROJECT_SOURCE_DIR="${CMAKE_SOURCE_DIR}")
target_compile_options(BallSimulator PRIVATE -Wall -Wpedantic -Werror)

