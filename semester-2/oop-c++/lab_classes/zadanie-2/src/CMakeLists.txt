add_library(
    my_lib STATIC
    mill.cpp
    ore.cpp
)

target_include_directories( my_lib
    PUBLIC
    ${CMAKE_SOURCE_DIR}/include
)

add_executable(
    zadanie-2
    main.cpp
)

target_link_libraries(
    zadanie-2
    my_lib
)

target_compile_options(zadanie-2 PRIVATE -Wall -Wpedantic -Werror)

