#pragma once

#include "FinancialInstrument.hpp"
#include "Money.hpp"
#include <memory>
#include <string>
#include <vector>


class Portfolio {
private:
  std::vector<std::unique_ptr<FinancialInstrument>> instruments;

public:
  Portfolio() = default;
  auto addInstrument(std::unique_ptr<FinancialInstrument> newInstrument) -> void;
  auto removeInstrument(const std::string &instrumentToRemove) -> bool;

  auto calculateReturnRate(const std::string &instrumentName,
                           const Money &sellPrice) const -> double;
  auto investedMoney() const -> Money;
};


