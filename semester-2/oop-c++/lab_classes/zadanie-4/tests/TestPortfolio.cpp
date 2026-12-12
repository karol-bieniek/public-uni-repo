#include <gtest/gtest.h>
#include "../include/Portfolio.hpp"
#include "../include/PublicBond.hpp"
#include "../include/CompanyShares.hpp"
#include <cmath>

TEST(Portfolio, AddInstrumentSuccessfully) {
    Portfolio portfolio;
    auto bond = std::make_unique<PublicBond>(Money(100, 0), 1, "Test", 0.05, 2);

    EXPECT_NO_THROW(portfolio.addInstrument(std::move(bond)));
}

TEST(Portfolio, AddInstrumentDuplicateThrows) {
    Portfolio portfolio;
    auto bond1 = std::make_unique<PublicBond>(Money(100, 0), 1, "test", 0.05, 2);
    auto bond2 = std::make_unique<PublicBond>(Money(100, 10), 1, "test", 0.05, 2);

    portfolio.addInstrument(std::move(bond1));
    EXPECT_THROW(portfolio.addInstrument(std::move(bond2)), std::invalid_argument);
}

TEST(Portfolio, RemoveInstrumentCorrectly) {
    Portfolio portfolio;
    auto bond = std::make_unique<PublicBond>(Money(100, 0), 1, "test", 0.05, 2);
    portfolio.addInstrument(std::move(bond));

    EXPECT_TRUE(portfolio.removeInstrument("test"));
    EXPECT_FALSE(portfolio.removeInstrument("test"));
}

TEST(Portfolio, CalculateReturnRate_CorrectValue) {
    Portfolio portfolio;
    auto bond = std::make_unique<PublicBond>(Money(100, 0), 2, "bond", 0.05, 2);
    portfolio.addInstrument(std::move(bond));

    Money sellPrice(110, 0);
    double intereset = 100 * 2 * std::pow(1.05, 2);
    double profit = 110 * 2 + (intereset - 200);
    double expected = (profit - 200) / 200 * 100;

    EXPECT_DOUBLE_EQ(portfolio.calculateReturnRate("bond", sellPrice), expected);
}

TEST(Portfolio, CalculateReturnRate_ThrowsIfNotFound) {
    Portfolio portfolio;
    Money sellPrice(120, 0);
    EXPECT_THROW(portfolio.calculateReturnRate("test", sellPrice), std::invalid_argument);
}

TEST(PortfolioTest, InvestedMoneyCalculation) {
  Portfolio portfolio;
  portfolio.addInstrument(
      std::make_unique<CompanyShares>(Money(10, 50), 2, "test", Money(0, 0)));

  portfolio.addInstrument(
      std::make_unique<CompanyShares>(Money(20, 25), 3, "test2", Money(0, 0)));

  Money expected(81, 75);
  EXPECT_EQ(portfolio.investedMoney(), expected);
}
