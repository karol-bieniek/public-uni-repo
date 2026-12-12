#pragma once

class Money {
private:
  int zl;
  int gr;
  auto normalize() -> void;

public:
  Money() = default;
  Money(int zl, int gr);
  auto operator+=(const Money &other) -> Money&;
  auto operator-=(const Money &other) -> Money&;

  auto getZl() const -> int;
  auto getGr() const -> int;
};


auto operator==(const Money &lhs, const Money &rhs) -> bool;
auto operator+(const Money &lhs, const Money &rhs) -> Money;
auto operator-(const Money &lhs, const Money &rhs) -> Money;
auto operator*(int amount, const Money &money) -> Money;
auto operator*(const Money &money, int amount) -> Money;


namespace moneyoperation {
  auto toDouble(const Money &money) -> double;
}
