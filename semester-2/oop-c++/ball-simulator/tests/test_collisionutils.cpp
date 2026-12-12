#include "gtest/gtest.h"
#include <algorithm>

#include "../include/collisionutils.hpp"
#include "../include/Ball.hpp"
#include "../include/constants.hpp"


#include "testutils.hpp"


TEST(calculateVelocityInColision, x_axis) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector(50, 50));
  ball2.setPosition(Vector(70, 50));
  ball1.setVelocityVector(Vector(100, 0));
  ball2.setVelocityVector(Vector(-50, 0));

  auto newVel1 = collisionutils::calculateVelocityInColision(ball1, ball2);
  auto newVel2 = collisionutils::calculateVelocityInColision(ball2, ball1);

  EXPECT_DOUBLE_EQ(newVel1.x, -50);
  EXPECT_DOUBLE_EQ(newVel2.x, 100);
  EXPECT_DOUBLE_EQ(newVel1.y, 0);
  EXPECT_DOUBLE_EQ(newVel2.y, 0);
}

TEST(calculateVelocityInColision, zero_vector) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector(50, 50));
  ball2.setPosition(Vector(70, 50));
  ball1.setVelocityVector(Vector(100, 0));
  ball2.setVelocityVector(Vector(0, 0));

  auto newVel1 = collisionutils::calculateVelocityInColision(ball1, ball2);

  EXPECT_DOUBLE_EQ(newVel1.x, 0);
  EXPECT_DOUBLE_EQ(newVel1.y, 0);
}

TEST(calculateVelocityInColision, same_position) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector(50, 50));
  ball2.setPosition(Vector(50, 50));
  ball1.setVelocityVector(Vector(100, 50));
  ball2.setVelocityVector(Vector(-100, -50));

  auto newVel = collisionutils::calculateVelocityInColision(ball1, ball2);

  EXPECT_DOUBLE_EQ(newVel.x, 100);
  EXPECT_DOUBLE_EQ(newVel.y, 50);
}

TEST(calculateVelocityInColision, diagonal) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector(0, 0));
  ball2.setPosition(Vector(1, 1));
  ball1.setVelocityVector(Vector(1, 1));
  ball2.setVelocityVector(Vector(-1, -1));

  auto newVel = collisionutils::calculateVelocityInColision(ball1, ball2);

  EXPECT_DOUBLE_EQ(newVel.x, -1);
  EXPECT_DOUBLE_EQ(newVel.y, -1);
}



TEST(calculateNewPositionOutOfWall, no_movement) {
    auto prevPos = Vector{3.14, -2.71};
    auto currPos = Vector{3.14, -2.71};
    double param = 0.5;

    auto result = collisionutils::calculateNewPositionOutOfWall(param, prevPos, currPos);
    EXPECT_DOUBLE_EQ(result.x, prevPos.x);
    EXPECT_DOUBLE_EQ(result.y, prevPos.y);
}

TEST(calculateNewPositionOutOfWall, positive_dx_and_dy) {
    auto prevPos = Vector{0, 0};
    auto currPos = Vector{1, 1};
    double param = 0.5;

    auto result = collisionutils::calculateNewPositionOutOfWall(param, prevPos, currPos);

    EXPECT_DOUBLE_EQ(result.x, 0.5 - constants::epsilon);
    EXPECT_DOUBLE_EQ(result.y, 0.5 - constants::epsilon);
}

TEST(calculateNewPositionOutOfWall, negative_dx_zero_dy) {
    auto prevPos = Vector{1, 1};
    auto currPos = Vector{0, 1};
    double param = 0.25;

    auto result = collisionutils::calculateNewPositionOutOfWall(param, prevPos, currPos);

    EXPECT_DOUBLE_EQ(result.x, 0.75 + constants::epsilon);
    EXPECT_DOUBLE_EQ(result.y, 1);
}

TEST(calculateNewPositionOutOfWall, zero_param) {
    auto prevPos = Vector{2, 5};
    auto currPos = Vector{4, 10};
    double param = 0.;


    Vector result = collisionutils::calculateNewPositionOutOfWall(param, prevPos, currPos);

    EXPECT_DOUBLE_EQ(result.x, 2 - constants::epsilon);
    EXPECT_DOUBLE_EQ(result.y, 5 - constants::epsilon);
}


TEST(calculateNewPositionOutOfWall, positive_dy_zero_dx) {
    auto prevPos = Vector{1, 1};
    auto currPos = Vector{1, 2};
    double param = 0.5;

    auto result = collisionutils::calculateNewPositionOutOfWall(param, prevPos, currPos);

    EXPECT_DOUBLE_EQ(result.x, 1);
    EXPECT_DOUBLE_EQ(result.y, 1.5 - constants::epsilon);
}




TEST(solveCollisionTime, quadratic_no_real_roots) {
  auto result = collisionutils::solveCollisionTime(1, 0, 1, 1);
  EXPECT_FALSE(result.has_value());
}

TEST(solveCollisionTime, quadratic_both_roots_out_of_range) {
  auto result = collisionutils::solveCollisionTime(1, -6, 8, 1);
  EXPECT_FALSE(result.has_value());
}

TEST(solveCollisionTime, quadratic_one_root_valid) {
  auto result = collisionutils::solveCollisionTime(1, -3, 2, 2);
  EXPECT_TRUE(result.has_value());
  EXPECT_DOUBLE_EQ(result.value(), 1);
}

TEST(solveCollisionTime, quadratic_both_roots_valid) {
  auto result = collisionutils::solveCollisionTime(1, -5, 6, 5);
  EXPECT_TRUE(result.has_value());
  EXPECT_DOUBLE_EQ(result.value(), 2);
}

TEST(solveCollisionTime, quadratic_root_at_zero) {
  auto result = collisionutils::solveCollisionTime(1, -2, 0, 5);
  EXPECT_TRUE(result.has_value());
  EXPECT_DOUBLE_EQ(result.value(), 0);
}

TEST(solveCollisionTime, quadratic_root_at_dt) {
  auto result = collisionutils::solveCollisionTime(1, -2, 1, 1);
  EXPECT_TRUE(result.has_value());
  EXPECT_DOUBLE_EQ(result.value(), 1);
}


TEST(solveCollisionTime, linear_valid_root) {
  auto result = collisionutils::solveCollisionTime(0, 2, -4, 5);
  EXPECT_TRUE(result.has_value());
  EXPECT_DOUBLE_EQ(result.value(), 2);
}

TEST(solveCollisionTime, linear_root_out_of_range) {
  auto result = collisionutils::solveCollisionTime(0, 2, -4, 1);
  EXPECT_FALSE(result.has_value());
}

TEST(solveCollisionTime, linear_root_negative) {
  auto result = collisionutils::solveCollisionTime(0, 2, 4, 10);
  EXPECT_FALSE(result.has_value());
}

TEST(solveCollisionTime, linear_root_at_zero) {
    auto result = collisionutils::solveCollisionTime(0, 5, 0, 10);
    ASSERT_TRUE(result.has_value());
    EXPECT_DOUBLE_EQ(result.value(), 0);
}


TEST(solveCollisionTime, constant_equation_zero_equals_zero) {
  auto result = collisionutils::solveCollisionTime(0.0, 0.0, 0.0, 10);
  ASSERT_TRUE(result.has_value());
  EXPECT_DOUBLE_EQ(result.value(), 0);
}

TEST(solveCollisionTime, constant_equation_nonzero_equals_zero) {
  auto result = collisionutils::solveCollisionTime(0, 0, 5, 10);
  EXPECT_FALSE(result.has_value());
}



TEST(buildSpatialGrid, no_balls) {
  auto grid = collisionutils::buildSpatialGrid({}, {100, 100});
  EXPECT_TRUE(grid.empty());
}


TEST(buildSpatialGrid, no_window_size) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisionutils::buildSpatialGrid(balls, Vector{0, 0});
  EXPECT_TRUE(grid.empty());
}



TEST(buildSpatialGrid, negative_window_size) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisionutils::buildSpatialGrid(balls, Vector{-50, 10});
  EXPECT_TRUE(grid.empty());
}


TEST(buildSpatialGrid, balls_in_different_cells) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();
  ball1.setPosition(100, 100);
  ball2.setPosition(300,300);
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisionutils::buildSpatialGrid(balls, Vector{600, 600});

  EXPECT_TRUE(std::ranges::contains(grid.at(32), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(112), 1));
  EXPECT_EQ(grid.size(), 225);
}

TEST(buildSpatialGrid, balls_in_same_cells) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();
  ball1.setPosition(100, 100);
  ball2.setPosition(100,105);
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisionutils::buildSpatialGrid(balls, Vector{600, 600});

  EXPECT_TRUE(std::ranges::contains(grid.at(32), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(32), 1));
  EXPECT_EQ(grid.size(), 225);
}

TEST(buildSpatialGrid, ball_in_four_cells) {
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();
  ball1.setPosition(80, 80);
  auto balls = std::vector<Ball>{ball1 };
  auto grid = collisionutils::buildSpatialGrid(balls, Vector{600, 600});

  EXPECT_TRUE(std::ranges::contains(grid.at(32), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(31), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(16), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(17), 0));

  EXPECT_EQ(grid.size(), 225);

}