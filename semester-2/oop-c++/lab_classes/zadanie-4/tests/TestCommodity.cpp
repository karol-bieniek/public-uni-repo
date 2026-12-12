#include <gtest/gtest.h>
#include "../include/Commodity.hpp"

TEST(Commodity, ValidConstruction) {
    Commodity gold(Money(100, 50), 10, "Gold");
    EXPECT_EQ(gold.getName(), "Gold");
}

TEST(Commodity, NegativeAmountThrows) {
  EXPECT_THROW(Commodity oil(Money(70, 0), -5, "Gold"), std::invalid_argument);

}

TEST(Commodity, EmptyNameThrows) {
  EXPECT_THROW(Commodity silver(Money(10, 10), 2, ""), std::invalid_argument);
}


TEST(Commodity, CalculateReturnRatePositive) {
    Commodity silver(Money(20, 0), 5, "Gold");
    Money sellPrice(25, 0);
    double rate = silver.calculateReturnRate(sellPrice);
    EXPECT_DOUBLE_EQ(rate, 25);
}

TEST(Commodity, CalculateReturnRateNegative) {
    Commodity copper(Money(30, 0), 3, "Gold");
    Money sellPrice(20, 0);
    double rate = copper.calculateReturnRate(sellPrice);
    EXPECT_NEAR(rate, -33.3333, 0.001);
}

TEST(Commodity, CalculateReturnRateZero) {
    Commodity platinum(Money(50, 0), 2, "Gold");
    Money sellPrice(50, 0);
    double rate = platinum.calculateReturnRate(sellPrice);
    EXPECT_DOUBLE_EQ(rate, 0);
}