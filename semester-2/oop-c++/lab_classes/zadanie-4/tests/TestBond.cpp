#include <cmath>
#include <gtest/gtest.h>
#include "../include/Bond.hpp"

TEST(Bond, CalculateReturnRatePositiveInterest) {
    Money purchasePrice(100, 0);
    Bond bond(purchasePrice, 10, "test", 0.05, 2);

    Money sellPrice(110, 0);
    double expectedProfit = ((1100 + (1000 * (pow(1.05, 2) - 1))) - 1000) / 1000 * 100;
    EXPECT_DOUBLE_EQ(bond.calculateReturnRate(sellPrice), expectedProfit);
}

TEST(Bond, CalculateReturnRateZeroInterestNoGain) {
    Money purchasePrice(100, 0);
    Bond bond(purchasePrice, 5, "test", 0, 5);

    Money sellPrice(100, 0);
    EXPECT_DOUBLE_EQ(bond.calculateReturnRate(sellPrice), 0);
}

TEST(Bond, CalculateReturnRate_LossDespiteInterest) {
    Money purchasePrice(100, 0);
    Bond bond(purchasePrice, 2, "test", 0.05, 3);

    Money sellPrice(90, 0);
    double initial = 200.0;
    double compounded = initial * pow(1.05, 3);
    double finalValue = 180 + (compounded - initial);
    double profit = finalValue - initial;
    double expectedRate = profit / initial * 100;

    EXPECT_DOUBLE_EQ(bond.calculateReturnRate(sellPrice), expectedRate);
}

TEST(Bond, ThrowsOnNegativeInterestRate) {
    Money purchasePrice(100, 0);
    EXPECT_THROW(
        { Bond bond(purchasePrice, 1, "test", -0.01, 1); },
        std::invalid_argument);
}


TEST(Bond, ThrowsOnNegativeYears) {
  Money purchasePrice(100, 0);
  EXPECT_THROW(
      { Bond bond(purchasePrice, 1, "test", 0.03, -2); },
      std::invalid_argument);
  
}