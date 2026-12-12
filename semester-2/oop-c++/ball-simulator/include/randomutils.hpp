#pragma once
#include "Vector.hpp"
#include <cstddef>



namespace randomutils {
  auto generateRandomVector(double start, double end) -> Vector;
  auto randomIndex(int size) -> size_t;
}