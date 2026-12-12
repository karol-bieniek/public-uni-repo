#pragma once
#include "FinancialInstrument.hpp"
#include <string>

class Bond : public FinancialInstrument {
protected:
  double interestRate;
  int yearsAfterStart;
public:
  Bond(Money purchasePrice, int amount, const std::string &name, double interestRate, int yearsAfterStart);
  virtual auto calculateReturnRate(const Money &sellPrice) const -> double override;
};