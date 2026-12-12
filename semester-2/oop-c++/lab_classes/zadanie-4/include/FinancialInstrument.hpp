#pragma once
#include "Money.hpp"
#include <string>

class FinancialInstrument {
protected:
  std::string name;
  Money purchasePrice;
  int amount;
  FinancialInstrument(Money purchasePrice, int amount, const std::string &name);

public:
  auto getName() const -> const std::string &;
  auto getPurchasePrice() const -> const Money &;
  auto getAmount() const -> int;


  virtual ~FinancialInstrument() = default;
  virtual auto calculateReturnRate(const Money &sellPrice) const -> double = 0;
};