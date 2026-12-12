#include "gtest/gtest.h"
#include <stdexcept>
#include "../include/Vector.hpp"



TEST(Vector, constructor) {
  auto vector = Vector{1, 1};
  EXPECT_EQ(vector.x, 1);
  EXPECT_EQ(vector.y, 1);
}


TEST(Vector, normalize) {
  auto vector = Vector{3, 4};
  auto normalized = vectoroperations::normalize(vector);
  EXPECT_EQ(normalized.x, 0.6);
  EXPECT_EQ(normalized.y, 0.8);
}

TEST(Vector, normalize_mag_zero) {
  auto vector = Vector{0 ,0};
  auto normalized = vectoroperations::normalize(vector);
  EXPECT_EQ(normalized.x, 0);
  EXPECT_EQ(normalized.y, 0);
}

TEST(Vector, scalar_product) {
  auto vector1 = Vector{3, 4};
  auto vector2 = Vector{3, 4};

  auto scalar = vectoroperations::scalarProduct(vector1, vector2);
  EXPECT_EQ(scalar, 25);
}

TEST(Vector, magnitude) {
  auto vector = Vector{3,4};
  EXPECT_EQ(vectoroperations::magnitude(vector), 5);
}

TEST(Vector, reserse) {
  auto vector = Vector{3, 4};
  vector = vectoroperations::reverseX(vector);
  EXPECT_EQ(vector.x, -3);
  EXPECT_EQ(vector.y, 4);

  vector = vectoroperations::reverseY(vector);
  EXPECT_EQ(vector.x, -3);
  EXPECT_EQ(vector.y, -4);
}


TEST(Vector, operator_add) {
  auto vector1 = Vector{3, 4};
  auto vector2 = Vector{3, 4};

  auto vector3 = vector1 + vector2;
  EXPECT_EQ(vector3.x, 6);
  EXPECT_EQ(vector3.y, 8);

  vector3 += vector1;
  EXPECT_EQ(vector3.x, 9);
  EXPECT_EQ(vector3.y, 12);
}

TEST(Vector, operator_sub) {
  auto vector1 = Vector{3, 4};
  auto vector2 = Vector{3, 4};

  auto vector3 = vector1 - vector2;
  EXPECT_EQ(vector3.x, 0);
  EXPECT_EQ(vector3.y, 0);

  vector3 -= vector1;
  EXPECT_EQ(vector3.x, -3);
  EXPECT_EQ(vector3.y, -4);
}

TEST(Vector, operator_mul) {
  auto vector = Vector{3, 4};

  vector = vector * 3;
  EXPECT_EQ(vector.x, 9);
  EXPECT_EQ(vector.y, 12);

  vector = 2 * vector;
  EXPECT_EQ(vector.x, 18);
  EXPECT_EQ(vector.y, 24);
}


TEST(Vector, operator_div) {
  auto vector = Vector{8, 8};

  vector = vector / 2;
  EXPECT_EQ(vector.x, 4);
  EXPECT_EQ(vector.y, 4);

  EXPECT_THROW(vector = vector / 0, std::runtime_error);
  EXPECT_THROW(vector = vector / 1e-9, std::runtime_error);
}

TEST(Vector, operator_equality) {
  auto vector1 = Vector{1.000000001, 2};
  auto vector2= Vector{1.000000002, 2};
  EXPECT_TRUE(vector1 == vector2);

  auto vector3 = Vector{1.1, 2};
  EXPECT_FALSE(vector1 == vector3);
}

