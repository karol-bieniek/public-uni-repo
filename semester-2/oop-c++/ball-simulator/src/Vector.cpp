#include "../include/Vector.hpp"
#include <cmath>
#include <cstdlib>
#include <stdexcept>
#include "../include/constants.hpp"


Vector::Vector(double X, double Y) : x{X}, y{Y} {}
auto Vector::operator+=(const Vector &other) -> Vector& {
  x += other.x;
  y += other.y;
  return *this;
}

auto Vector::operator-=(const Vector &other) -> Vector& {
  x -= other.x;
  y -= other.y;
  return *this;
}


auto vectoroperations::reverseX(const Vector &vector) -> Vector {
  return Vector{-vector.x, vector.y};
}

auto vectoroperations::reverseY(const Vector &vector) -> Vector {
  return Vector{vector.x, -vector.y};
}



auto vectoroperations::normalize(const Vector &vector) -> Vector {
  double magnitude = vectoroperations::magnitude(vector);
  if (magnitude < constants::epsilon) {
    return Vector{0,0};
  }
  return vector / magnitude;
}


auto vectoroperations::scalarProduct(const Vector &lhs,
                                     const Vector &rhs) -> double {
  return lhs.x * rhs.x + lhs.y * rhs.y;
}

auto vectoroperations::magnitude(const Vector &vector) -> double {
  return std::hypot(vector.x, vector.y);
}





auto operator+(const Vector &lhs, const Vector &rhs) -> Vector {
  return Vector{lhs.x + rhs.x, lhs.y + rhs.y};
}

auto operator-(const Vector &lhs, const Vector &rhs) -> Vector {
  return Vector{lhs.x - rhs.x, lhs.y - rhs.y};
}

auto operator*(const Vector &vector, double scalar) -> Vector {
  return Vector{vector.x * scalar, vector.y*scalar};
}

auto operator*(double scalar, const Vector &vector) -> Vector {
  return Vector{vector.x * scalar, vector.y*scalar};
}

auto operator/(const Vector &vector, double scalar) -> Vector {
  if (std::abs(scalar) < constants::epsilon) {
    throw std::runtime_error("Division by zero");
    }
  return Vector{vector.x / scalar, vector.y/scalar};
}

auto operator==(const Vector &lhs, const Vector &rhs) -> bool {;
  return std::abs(lhs.x - rhs.x) < constants::epsilon && std::abs(lhs.y - rhs.y) < constants::epsilon;
}
