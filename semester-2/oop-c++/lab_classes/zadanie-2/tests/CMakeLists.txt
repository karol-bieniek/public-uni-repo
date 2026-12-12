add_executable(
        unit_tests
        test_mill.cpp
        test_ore.cpp
)

target_link_libraries(
        unit_tests
        my_lib
        GTest::gtest_main       # nie potrzeba w testach pisać tego smiesznego maina
)

enable_testing()

include(GoogleTest)
gtest_discover_tests(unit_tests)