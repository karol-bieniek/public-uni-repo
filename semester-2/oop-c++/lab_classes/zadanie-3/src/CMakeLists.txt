add_library(
    my_lib STATIC
    FileRAII.cpp
)

target_include_directories( my_lib
    PUBLIC
    ${CMAKE_SOURCE_DIR}/include
)

add_executable(
    zadanie-3
    main.cpp
)

target_link_libraries(
    zadanie-3
    my_lib
)

target_compile_options(zadanie-3 PRIVATE -Wall -Wpedantic -Werror)

