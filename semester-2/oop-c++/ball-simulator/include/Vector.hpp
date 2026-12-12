#pragma once


class Vector {
public:
  double x;
  double y;

  Vector(double X, double Y);
  Vector() = default;

  auto operator+=(const Vector &other) -> Vector&;
  auto operator-=(const Vector &other) -> Vector&;
};



namespace vectoroperations {
  auto normalize(const Vector &vector) -> Vector;
  auto scalarProduct(const Vector &lhs, const Vector &rhs) -> double;
  auto magnitude(const Vector &vector) -> double;
  auto reverseX(const Vector &vector) -> Vector;
  auto reverseY(const Vector &vector) -> Vector;
}



auto operator+(const Vector &lhs, const Vector &rhs) -> Vector;
auto operator-(const Vector &lhs, const Vector &rhs) -> Vector;
auto operator*(const Vector &vector, double scalar) -> Vector;
auto operator*(double scalar, const Vector &vector) -> Vector;
auto operator/(const Vector &vector, double scalar) -> Vector;
auto operator==(const Vector &lhs, const Vector &rhs) -> bool;


