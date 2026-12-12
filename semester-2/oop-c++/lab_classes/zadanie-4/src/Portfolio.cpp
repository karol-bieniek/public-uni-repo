#include "../include/Portfolio.hpp"
#include <algorithm>
#include <stdexcept>
#include <utility>
#include <vector>



auto Portfolio::addInstrument(
    std::unique_ptr<FinancialInstrument> newInstrument) -> void {

  auto it = std::ranges::find_if(instruments, [&](const auto &instr) {
    return instr->getName() == newInstrument->getName();
  });

  if (it == instruments.end()) {
    instruments.push_back(std::move(newInstrument));
  } else {
    throw std::invalid_argument("Financial intrument with this name is already in portfolio");
  }


}

auto Portfolio::removeInstrument(const std::string &instrumentToRemove)
    -> bool {
  auto removed = std::erase_if(instruments, [&](const auto &instr) {
    return instr->getName() == instrumentToRemove;
  });

  if (removed == 0) {
    return false;
  } else {
    return true;
  }
}

auto Portfolio::calculateReturnRate(const std::string &instrumentName,
                                    const Money &sellPrice) const -> double {
  auto it = std::ranges::find_if(instruments, [&](const auto &instr) {
    return instr->getName() == instrumentName;
  });

  if (it != instruments.end()) {
    return it->get()->calculateReturnRate(sellPrice);
  } else {
    throw std::invalid_argument("Financial intrument with this name is not in portfolio");
  }
}

auto Portfolio::investedMoney() const -> Money {
  auto allMoney = Money{0, 0};
  for (const auto &instr : instruments) {
    allMoney += instr->getPurchasePrice() * instr->getAmount();
  }
  return allMoney;
}






