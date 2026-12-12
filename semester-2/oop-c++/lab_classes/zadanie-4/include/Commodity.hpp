#pragma once
#include "FinancialInstrument.hpp"


class Commodity : public FinancialInstrument {
public:
  Commodity(Money purchasePrice, int amount, const std::string &name);
  auto calculateReturnRate(const Money &sellPrice) const -> double override;
};
