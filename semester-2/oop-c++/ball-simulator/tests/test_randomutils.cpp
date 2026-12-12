#include "gtest/gtest.h"
#include <stdexcept>

#include "../include/randomutils.hpp"


TEST(generateRandomVector, correct_order) {
  auto vector = randomutils::generateRandomVector(1, 2);
  EXPECT_GE(vector.x, 1);
  EXPECT_GE(vector.y, 1);
  EXPECT_LE(vector.x, 2);
  EXPECT_LE(vector.y, 2);
}


TEST(generateRandomVector, reverse_order) {
  auto vector = randomutils::generateRandomVector(2, -1);
  EXPECT_GE(vector.x, -1);
  EXPECT_GE(vector.y, -1);
  EXPECT_LE(vector.x, 2);
  EXPECT_LE(vector.y, 2);
}

TEST(generateRandomVector, multiple_runs) {
  for (int i = 0; i < 100; ++i) {
    auto vec = randomutils::generateRandomVector(-5, 5);
    EXPECT_GE(vec.x, -5);
    EXPECT_LE(vec.x, 5);
    EXPECT_GE(vec.y, -5);
    EXPECT_LE(vec.y, 5);
  }
}


TEST(randomIndex, normal) {
  auto id = randomutils::randomIndex(10);
  EXPECT_GE(id, 0);
  EXPECT_LE(id, 9);
}

TEST(randomIndex, non_positive_size) {
  EXPECT_THROW(randomutils::randomIndex(-10), std::invalid_argument);
  EXPECT_THROW(randomutils::randomIndex(0), std::invalid_argument);
}
