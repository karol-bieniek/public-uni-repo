#include "../include/FinancialInstrument.hpp"
#include <stdexcept>


FinancialInstrument::FinancialInstrument(Money purchasePrice, int amount,
                                         const std::string &name)
    : purchasePrice{purchasePrice}, amount{amount}, name{name} {
  if (amount < 0) {
    throw std::invalid_argument("Amount cannot be negative");
  }
  if (name=="") {
    throw std::invalid_argument("Name cannot be empty");
  }
}

auto FinancialInstrument::getName() const -> const std::string & {
  return name;
}
auto FinancialInstrument::getPurchasePrice() const -> const Money & {
  return purchasePrice;
}
auto FinancialInstrument::getAmount() const -> int {
  return amount;
}


