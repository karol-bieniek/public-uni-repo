#include <gtest/gtest.h>
#include "../include/CompanyShares.hpp"


TEST(CompanyShares, ValidConstruction) {
    CompanyShares shares(Money(100, 0), 10, "Test", Money(5, 0));
    EXPECT_EQ(shares.getName(), "Test");
}


TEST(CompanyShares, CalculateReturnRateWithProfitAndDividends) {
    CompanyShares shares(Money(100, 0), 10, "Test", Money(5, 0));
    Money sellPrice(110, 0);
    double rate = shares.calculateReturnRate(sellPrice);
    EXPECT_DOUBLE_EQ(rate, 15);
}

TEST(CompanyShares, CalculateReturnRateWithLossButDividends) {
    CompanyShares shares(Money(100, 0), 10, "Test", Money(10, 0));
    Money sellPrice(90, 0);
    double rate = shares.calculateReturnRate(sellPrice);
    EXPECT_DOUBLE_EQ(rate, 0);
}

TEST(CompanyShares, CalculateReturnRateZero) {
    CompanyShares shares(Money(50, 0), 4, "Test", Money(0, 0));
    Money sellPrice(50, 0);
    double rate = shares.calculateReturnRate(sellPrice);
    EXPECT_DOUBLE_EQ(rate, 0);
}
