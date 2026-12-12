#include "../include/Bond.hpp"
#include "../include/Money.hpp"
#include <stdexcept>
#include <cmath>

Bond::Bond(Money purchasePrice, int amount, const std::string &name,
           double interestRate, int yearsAfterStart)
    : FinancialInstrument{purchasePrice, amount, name},
      interestRate{interestRate}, yearsAfterStart{yearsAfterStart} {
  if (interestRate < 0) {
    throw std::invalid_argument("Interesent rate cannot be negative");
  }
  if (yearsAfterStart < 0) {
    throw std::invalid_argument("Year after start cannot be negative");
  }
}

auto Bond::calculateReturnRate(const Money &sellPrice) const -> double {
  double initialInvestment = moneyoperation::toDouble(purchasePrice) * amount;
  double finalValue = moneyoperation::toDouble(sellPrice) * amount +
                      initialInvestment * (std::pow(1.0 + interestRate, yearsAfterStart) - 1);

  double profit = finalValue - initialInvestment;

  return (profit / initialInvestment) * 100;
}
