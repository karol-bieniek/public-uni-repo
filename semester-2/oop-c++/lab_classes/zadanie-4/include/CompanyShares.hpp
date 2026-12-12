#pragma once
#include "FinancialInstrument.hpp"
#include "Money.hpp"
#include <string>

class CompanyShares : public FinancialInstrument {
private:
  Money dividendPerShare;
public:
  CompanyShares(Money purchasePrice, int amount, const std::string &name, const Money &dividendPerShare);
  auto calculateReturnRate(const Money &sellPrice) const -> double override;
};