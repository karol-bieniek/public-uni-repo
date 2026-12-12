add_executable(
        unit_tests
        test_FrameCounter.cpp
        test_Ball.cpp
        test_collisionutils.cpp
        test_Vector.cpp
        test_randomutils.cpp
        test_BallSimulator.cpp
        test_CollisionHandler.cpp
        test_SimulationFileHandler.cpp
)

target_link_libraries(
        unit_tests
        my_lib
        GTest::gtest_main
)

enable_testing()

include(GoogleTest)
gtest_discover_tests(unit_tests)