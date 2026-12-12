#include "../include/Money.hpp"
#include <cstdlib>




Money::Money(int zl, int gr) : zl{zl}, gr{gr} {
  normalize();
}

auto Money::operator+=(const Money &other) -> Money & {
  zl += other.getZl();
  gr += other.getGr();
  normalize();
  return *this;
}

auto Money::operator-=(const Money &other) -> Money & {
  zl -= other.getZl();
  gr -= other.getGr();
  normalize();
  return *this;
}

auto Money::normalize() -> void {
  if (gr >= 100) {
    zl += gr / 100;
    gr = gr % 100;
  }
  else if (gr < 0) {
    int borrow = (std::abs(gr) + 99) / 100;
    zl -= borrow;
    gr += borrow * 100;
  }
  else {
    return;
  }
}


auto Money::getZl() const -> int { return zl; }
auto Money::getGr() const -> int { return gr; }



auto operator==(const Money &lhs, const Money &rhs) -> bool {
  return lhs.getZl() == rhs.getZl() && lhs.getGr() == rhs.getGr();
}

auto operator+(const Money &lhs, const Money &rhs) -> Money {
  return Money{lhs.getZl() + rhs.getZl(), lhs.getGr() + rhs.getGr()};
}

auto operator-(const Money &lhs, const Money &rhs) -> Money {
  return Money{lhs.getZl() - rhs.getZl(), lhs.getGr() - rhs.getGr()};
}

auto operator*(int amount, const Money &money) -> Money {
  long totalGr = money.getZl() * 100 + money.getGr();
  totalGr = totalGr * amount;
  return Money{static_cast<int>(totalGr / 100), static_cast<int>(totalGr % 100)};
}

auto operator*(const Money &money, int amount) -> Money {
  long totalGr = money.getZl() * 100 + money.getGr();
  totalGr = totalGr * amount;
  return Money{static_cast<int>(totalGr / 100), static_cast<int>(totalGr % 100)};
}



auto moneyoperation::toDouble(const Money &money) -> double {
  return money.getZl() + static_cast<double>(money.getGr()) / 100;
}