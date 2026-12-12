#include "gtest/gtest.h"
#include <algorithm>
#include <vector>

#include "../include/collisions.hpp"
#include "../include/Ball.hpp"
#include "../include/constants.hpp"
#include "Vector.hpp"


class CollisionsTest : public ::testing::Test {
protected:
  Ball ball1;
  Ball ball2;

  auto SetUp() -> void override {
    ball1 = Ball{Vector{0, 0}, 10, Vector{50, 50},
                 InfectionStatus::Healthy, 10};
    ball2 = Ball{Vector{0, 0}, 10, Vector{50, 50},
                 InfectionStatus::Healthy, 10};
  }
};


TEST_F(CollisionsTest, change_infection_both_healty) {
  collisions::changeInfection(ball1, ball2);
  EXPECT_EQ(ball1.getInfectionStatus(), InfectionStatus::Healthy);
  EXPECT_EQ(ball2.getInfectionStatus(), InfectionStatus::Healthy);
}

TEST_F(CollisionsTest, change_infection_healty_and_afterInfection) {
  ball2.setInfectionStatus(InfectionStatus::AfterInfection);
  collisions::changeInfection(ball1, ball2);
  EXPECT_EQ(ball1.getInfectionStatus(), InfectionStatus::Healthy);
  EXPECT_EQ(ball2.getInfectionStatus(), InfectionStatus::AfterInfection);
}

TEST_F(CollisionsTest, change_infection_healty_and_infected) {
  ball2.setInfectionStatus(InfectionStatus::Infected);
  collisions::changeInfection(ball1, ball2);
  EXPECT_EQ(ball1.getInfectionStatus(), InfectionStatus::Infected);
  EXPECT_EQ(ball2.getInfectionStatus(), InfectionStatus::Infected);
}

TEST_F(CollisionsTest, change_infection_afterInfection_and_infected) {
  ball2.setInfectionStatus(InfectionStatus::Infected);
  ball1.setInfectionStatus(InfectionStatus::AfterInfection);

  collisions::changeInfection(ball1, ball2);
  EXPECT_EQ(ball1.getInfectionStatus(), InfectionStatus::AfterInfection);
  EXPECT_EQ(ball2.getInfectionStatus(), InfectionStatus::Infected);
}

TEST_F(CollisionsTest, change_infection_both_infected) {
  ball1.setInfectionStatus(InfectionStatus::Infected);
  ball2.setInfectionStatus(InfectionStatus::Infected);

  collisions::changeInfection(ball1, ball2);
  EXPECT_EQ(ball1.getInfectionStatus(), InfectionStatus::Infected);
  EXPECT_EQ(ball2.getInfectionStatus(), InfectionStatus::Infected);
}


TEST_F(CollisionsTest, calcutale_vector_1) {
  ball1.setPosition(Vector(50, 50));
  ball2.setPosition(Vector(70, 50));
  ball1.setVelocityVector(Vector(100, 0));
  ball2.setVelocityVector(Vector(-50, 0));

  auto newVel1 = collisions::calculateVelocityInColision(ball1, ball2);
  auto newVel2 = collisions::calculateVelocityInColision(ball2, ball1);

  EXPECT_DOUBLE_EQ(newVel1.x, -50);
  EXPECT_DOUBLE_EQ(newVel2.x, 100);
}

TEST_F(CollisionsTest, calcutale_vector_2) {
  ball2.setPosition(Vector(70, 50));
  ball1.setVelocityVector(Vector(100, 0));
  ball2.setVelocityVector(Vector(0, 0));

  auto newVel1 = collisions::calculateVelocityInColision(ball1, ball2);

  EXPECT_DOUBLE_EQ(newVel1.x, 0);
  EXPECT_DOUBLE_EQ(newVel1.y, 0);
}

TEST_F(CollisionsTest, calcutale_vector_zero_distance) {
  auto newVel1 = collisions::calculateVelocityInColision(ball1, ball2);

  EXPECT_DOUBLE_EQ(newVel1.x, 0);
  EXPECT_DOUBLE_EQ(newVel1.y, 0);
}


TEST_F(CollisionsTest, calcutale_vector_3) {
  ball2.setPosition(Vector(50, 70));
  ball1.setVelocityVector(Vector(0, 100));
  ball2.setVelocityVector(Vector(0, -50));

  auto newVel1 = collisions::calculateVelocityInColision(ball1, ball2);

  EXPECT_DOUBLE_EQ(newVel1.x, 0);
  EXPECT_DOUBLE_EQ(newVel1.y, -50);
}

TEST_F(CollisionsTest, calcutale_vector_4) {
  ball2.setPosition(Vector(200, 200));
  ball1.setVelocityVector(Vector(100, 60));
  ball2.setVelocityVector(Vector(110, -60));

  auto newVel1 = collisions::calculateVelocityInColision(ball1, ball2);

  EXPECT_DOUBLE_EQ(newVel1.x, 45);
  EXPECT_NEAR(newVel1.y, 5, constants::epsilon);
}



TEST_F(CollisionsTest, ball_collision_same_X_axis) {
  ball1.setPosition(100, 100);
  ball2.setPosition(100, 110);

  ball1.setVelocityVector(Vector{0, -10});
  ball2.setVelocityVector(Vector{0, 10});

  EXPECT_TRUE(collisions::ballCollision(ball1, ball2));

  auto pos1 = ball1.getPosition();
  auto pos2 = ball2.getPosition();
  EXPECT_DOUBLE_EQ(pos1.x, 100);
  EXPECT_DOUBLE_EQ(pos1.y, 95);
  EXPECT_DOUBLE_EQ(pos2.x, 100);
  EXPECT_DOUBLE_EQ(pos2.y, 115);

  auto vel1 = ball1.getVelocityVector();
  auto vel2 = ball2.getVelocityVector();
  EXPECT_DOUBLE_EQ(vel1.x, 0);
  EXPECT_DOUBLE_EQ(vel1.y, 10);
  EXPECT_DOUBLE_EQ(vel2.x, 0);
  EXPECT_DOUBLE_EQ(vel2.y, -10);
}


TEST_F(CollisionsTest, ball_collision_same_Y_axis) {
  ball1.setPosition(100, 100);
  ball2.setPosition(110, 100);

  ball1.setVelocityVector(Vector{-10, 0});
  ball2.setVelocityVector(Vector{10, 0});

  EXPECT_TRUE(collisions::ballCollision(ball1, ball2));

  auto pos1 = ball1.getPosition();
  auto pos2 = ball2.getPosition();
  EXPECT_DOUBLE_EQ(pos1.x, 95);
  EXPECT_DOUBLE_EQ(pos1.y, 100);
  EXPECT_DOUBLE_EQ(pos2.x, 115);
  EXPECT_DOUBLE_EQ(pos2.y, 100);

  auto vel1 = ball1.getVelocityVector();
  auto vel2 = ball2.getVelocityVector();
  EXPECT_DOUBLE_EQ(vel1.x, 10);
  EXPECT_DOUBLE_EQ(vel1.y, 0);
  EXPECT_DOUBLE_EQ(vel2.x, -10);
  EXPECT_DOUBLE_EQ(vel2.y, 0);
}


TEST_F(CollisionsTest, ball_collision_edge_touch) {
  ball1.setPosition(100, 100);
  ball2.setPosition(120, 100);
  ball1.setVelocityVector(Vector{0, 50});
  ball2.setVelocityVector(Vector{0, 50});
  EXPECT_TRUE(collisions::ballCollision(ball1, ball2));

  auto pos1 = ball1.getPosition();
  auto pos2 = ball2.getPosition();
  EXPECT_DOUBLE_EQ(pos1.x, 100);
  EXPECT_DOUBLE_EQ(pos1.y, 100);
  EXPECT_DOUBLE_EQ(pos2.x, 120);
  EXPECT_DOUBLE_EQ(pos2.y, 100);

  EXPECT_EQ(ball1.getVelocityVector(), (Vector{0, 50}));
  EXPECT_EQ(ball2.getVelocityVector(), (Vector{0, 50}));
}

TEST_F(CollisionsTest, ball_collision_three_ball_in_collision_in_line) {
  ball1.setPosition(95, 100);
  ball2.setPosition(110, 100);
  ball1.setVelocityVector(Vector{-10, 0});
  ball2.setVelocityVector(Vector{10, 0});

  auto ball3 = Ball{Vector{5,0}, 10, Vector{125, 100}, InfectionStatus::Healthy, 1};

  EXPECT_TRUE(collisions::ballCollision(ball1, ball2));
  EXPECT_TRUE(collisions::ballCollision(ball2, ball3));
  EXPECT_FALSE(collisions::ballCollision(ball1, ball3));

  auto pos1 = ball1.getPosition();
  auto pos2 = ball2.getPosition();
  auto pos3 = ball3.getPosition();


  EXPECT_DOUBLE_EQ(pos1.x, 92.5);
  EXPECT_DOUBLE_EQ(pos1.y, 100);

  EXPECT_DOUBLE_EQ(pos2.x, 108.75);
  EXPECT_DOUBLE_EQ(pos2.y, 100);

  EXPECT_DOUBLE_EQ(pos3.x, 128.75);
  EXPECT_DOUBLE_EQ(pos3.y, 100);

  auto vel1 = ball1.getVelocityVector();
  auto vel2 = ball2.getVelocityVector();
  auto vel3 = ball3.getVelocityVector();

  EXPECT_DOUBLE_EQ(vel1.x, 10);
  EXPECT_DOUBLE_EQ(vel1.y, 0);

  EXPECT_DOUBLE_EQ(vel2.x, 5);
  EXPECT_DOUBLE_EQ(vel2.y, 0);

  EXPECT_DOUBLE_EQ(vel3.x, -10);
  EXPECT_DOUBLE_EQ(vel3.y, 0);
}



TEST_F(CollisionsTest, ball_collision_three_ball_in_collision_in_triangle) {
  ball1.setPosition(95, 100);
  ball2.setPosition(110, 100);
  ball1.setVelocityVector(Vector{-10, 0});
  ball2.setVelocityVector(Vector{10, 0});

  auto ball3 = Ball{Vector{5,0}, 10, Vector{111, 103}, InfectionStatus::Healthy, 1};

  EXPECT_TRUE(collisions::ballCollision(ball1, ball2));
  EXPECT_TRUE(collisions::ballCollision(ball2, ball3));
  EXPECT_TRUE(collisions::ballCollision(ball1, ball3));

  auto pos1 = ball1.getPosition();
  auto pos2 = ball2.getPosition();
  auto pos3 = ball3.getPosition();


  EXPECT_NEAR(pos1.x, 91.73, 1e-2);
  EXPECT_NEAR(pos1.y, 99.45, 1e-2);

  EXPECT_NEAR(pos2.x, 116.22, 1e-2);
  EXPECT_NEAR(pos2.y, 92.56, 1e-2);

  EXPECT_NEAR(pos3.x, 108.05, 1e-2);
  EXPECT_NEAR(pos3.y, 110.99, 1e-2);
  auto vel1 = ball1.getVelocityVector();
  auto vel2 = ball2.getVelocityVector();
  auto vel3 = ball3.getVelocityVector();

  EXPECT_NEAR(vel1.x, 7.49, 1e-2);
  EXPECT_NEAR(vel1.y, -1.77, 1e-2);

  EXPECT_NEAR(vel2.x, -7.0, 1e-2);
  EXPECT_NEAR(vel2.y, -6.0, 1e-2);

  EXPECT_NEAR(vel3.x, 4.51, 1e-2);
  EXPECT_NEAR(vel3.y, 7.77, 1e-2);
}



TEST_F(CollisionsTest, ball_collision_no_collision) {
  ball1.setPosition(0, 0);
  ball2.setPosition(500, 500);
  EXPECT_FALSE(collisions::ballCollision(ball1, ball2));
}



TEST_F(CollisionsTest, ball_collision_same_position) {
  ball1.setPosition(100,100);
  ball2.setPosition(100, 100);

  ball1.setVelocityVector(Vector{5, 0});
  ball2.setVelocityVector(Vector{-3, 0});

  EXPECT_TRUE(collisions::ballCollision(ball1, ball2));

  auto pos1 = ball1.getPosition();
  auto pos2 = ball2.getPosition();

  EXPECT_DOUBLE_EQ(pos1.x, 109.5);
  EXPECT_DOUBLE_EQ(pos1.y, 100);
  EXPECT_DOUBLE_EQ(pos2.x, 90.5);
  EXPECT_DOUBLE_EQ(pos2.y, 100);


  auto vel1 = ball1.getVelocityVector();
  auto vel2 = ball2.getVelocityVector();

  EXPECT_DOUBLE_EQ(vel1.x, -3.0);
  EXPECT_DOUBLE_EQ(vel1.y, 0);
  EXPECT_DOUBLE_EQ(vel2.x, 5);
  EXPECT_DOUBLE_EQ(vel2.y, 0);

}

// DOROBIĆ TESTU DLA ŚCIAN
TEST_F(CollisionsTest, wall_collision) {
  ball1.setPosition(200, 100);
  ball1.setVelocityVector(Vector{5, 5});

  collisions::wallCollision(ball1, Vector{200, 200}, 1);

  auto pos = ball1.getPosition();
  EXPECT_NEAR(pos.x, 190, 1e-7);
  EXPECT_NEAR(pos.y, 90, 1e-7);
}


//// DODAĆ TESTY DLA ŚCIAN
///////////////////////////////




TEST_F(CollisionsTest, build_spatial_grid_no_balls) {
  auto grid = collisions::buildSpatialGrid({}, {100, 100});
  EXPECT_TRUE(grid.empty());
}


TEST_F(CollisionsTest, build_spatial_grid_no_window_size) {
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisions::buildSpatialGrid(balls, Vector{0, 0});
  EXPECT_TRUE(grid.empty());
}



TEST_F(CollisionsTest, build_spatial_grid_negative_window_size) {
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisions::buildSpatialGrid(balls, Vector{-50, 10});
  EXPECT_TRUE(grid.empty());
}


TEST_F(CollisionsTest, build_spatial_grid_different_cells) {
  ball1.setPosition(100, 100);
  ball2.setPosition(300,300);
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisions::buildSpatialGrid(balls, Vector{600, 600});

  EXPECT_TRUE(std::ranges::contains(grid.at(32), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(112), 1));
  EXPECT_EQ(grid.size(), 225);
}

TEST_F(CollisionsTest, build_spatial_grid_same_cells) {
  ball1.setPosition(100, 100);
  ball2.setPosition(100,105);
  auto balls = std::vector<Ball>{ball1, ball2};
  auto grid = collisions::buildSpatialGrid(balls, Vector{600, 600});

  EXPECT_TRUE(std::ranges::contains(grid.at(32), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(32), 1));
  EXPECT_EQ(grid.size(), 225);
}

TEST_F(CollisionsTest, build_spatial_grid_ball_in_four_cells) {
  ball1.setPosition(80, 80);
  auto balls = std::vector<Ball>{ball1 };
  auto grid = collisions::buildSpatialGrid(balls, Vector{600, 600});

  EXPECT_TRUE(std::ranges::contains(grid.at(32), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(31), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(16), 0));
  EXPECT_TRUE(std::ranges::contains(grid.at(17), 0));

  EXPECT_EQ(grid.size(), 225);

}