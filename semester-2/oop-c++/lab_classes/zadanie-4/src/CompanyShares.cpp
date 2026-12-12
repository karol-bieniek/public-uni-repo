#include "../include/CompanyShares.hpp"


CompanyShares::CompanyShares(Money purchasePrice, int amount,
                             const std::string &name,
                             const Money &dividendPerShare)
    : FinancialInstrument{purchasePrice, amount, name},
      dividendPerShare{dividendPerShare} {}


auto CompanyShares::calculateReturnRate(const Money &sellPrice) const
    -> double {

  auto profit = sellPrice * amount + dividendPerShare * amount;
  return moneyoperation::toDouble(profit - purchasePrice * amount) /
         moneyoperation::toDouble(purchasePrice * amount) * 100;
  
}

