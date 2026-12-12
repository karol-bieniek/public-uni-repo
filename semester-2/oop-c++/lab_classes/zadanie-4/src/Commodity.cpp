#include "../include/Commodity.hpp"
#include <string>

Commodity::Commodity(Money purchasePrice, int amount, const std::string &name)
    : FinancialInstrument{purchasePrice, amount, name} {

}

auto Commodity::calculateReturnRate(const Money &sellPrice) const -> double {

  return moneyoperation::toDouble(sellPrice * amount - purchasePrice * amount) /
         moneyoperation::toDouble(purchasePrice * amount) * 100;
  

}