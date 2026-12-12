add_executable(
        unit_tests
        TestMoney.cpp
        TestCommodity.cpp
        TestCompanyShares.cpp
        TestBond.cpp
        TestPortfolio.cpp
)

target_link_libraries(
        unit_tests
        my_lib
        GTest::gtest_main     
)

# enable_testing()

include(GoogleTest)
gtest_discover_tests(unit_tests)