#include "../include/randomutils.hpp"
#include <random>
#include <stdexcept>


auto randomutils::generateRandomVector(double start, double end) -> Vector {
  std::random_device rd;
  std::mt19937 gen(rd());
  std::uniform_real_distribution<float> random(start, end);
  return Vector{random(gen), random(gen)};
}


auto randomutils::randomIndex(int size) -> size_t {
  if (size <= 0) {
    throw std::invalid_argument("Size must be positive");
  }
  std::random_device rd;
  std::mt19937 gen(rd());
  std::uniform_int_distribution<size_t> random(0, size - 1);
  return random(gen);
}