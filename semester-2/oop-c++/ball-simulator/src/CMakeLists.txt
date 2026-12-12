add_library(
    my_lib STATIC
    Ball.cpp
    BallSimulator.cpp
    collisionutils.cpp
    FrameCounter.cpp
    Vector.cpp
    randomutils.cpp
    SimulationFileHandler.cpp
    CollisionHandler.cpp
)

target_include_directories( my_lib
    PUBLIC
    ${CMAKE_SOURCE_DIR}/include
)

add_executable(
    BallSimulator
    main.cpp
)


target_link_libraries(
    BallSimulator
    my_lib
)

target_compile_definitions(BallSimulator PRIVATE PROJECT_SOURCE_DIR="${CMAKE_SOURCE_DIR}")
target_compile_options(BallSimulator PRIVATE -Wall -Wpedantic -Werror)

