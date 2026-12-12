add_library(
    my_lib STATIC
    Bond.cpp
    Commodity.cpp
    CompanyShares.cpp
    Portfolio.cpp
    FinancialInstrument.cpp
    Money.cpp

)

target_include_directories( my_lib
    PUBLIC
    ${CMAKE_SOURCE_DIR}/include
)

add_executable(
    zadanie-4
    main.cpp
)

target_link_libraries(
    zadanie-4
    my_lib
)

target_compile_options(zadanie-4 PRIVATE -Wall -Wpedantic -Werror)

