#include "../include/BallSimulator.hpp"
#include "../include/constants.hpp"

#include "Ball.hpp"
#include "Vector.hpp"

#include "gtest/gtest.h"
#include <stdexcept>
#include <vector>




TEST(BallSimulator, constructor) {
  auto cluster = BallSimulator{5, 10, 2, 1, Vector{1000, 1000}};
  EXPECT_EQ(cluster.getBalls().size(), 5);


  int stationaryCount = 0;
  int infectedCount = 0;
  for (const auto &ball : cluster.getBalls()) {

    EXPECT_EQ(ball.getRadius(), 10);

    EXPECT_GE(ball.getVelocityVector().x, constants::vectorRange.first);
    EXPECT_LE(ball.getVelocityVector().x, constants::vectorRange.second);
    EXPECT_GE(ball.getVelocityVector().y, constants::vectorRange.first);
    EXPECT_LE(ball.getVelocityVector().y, constants::vectorRange.second);

    if (ball.getVelocityVector() == Vector{0, 0})
      stationaryCount++;

    if (ball.getInfectionStatus() == InfectionStatus::Infected) {
      infectedCount++;
      EXPECT_TRUE(ball.getFrameCounter().isActive());
    } else {
      EXPECT_FALSE(ball.getFrameCounter().isActive());
      EXPECT_FALSE(ball.getFrameCounter().isElapsed());
    }
  }

  EXPECT_EQ(infectedCount, 1);
  EXPECT_EQ(stationaryCount, 2);
}


TEST(BallSimulator, construcktor_balls_placement) {
  const double radius = 5;
  BallSimulator cluster(100, radius, 0, 10, Vector{1000,1000});
  const auto& balls = cluster.getBalls();

  for (size_t i = 0; i < balls.size(); ++i) {
    for (size_t j = i + 1; j < balls.size(); ++j) {
      auto pos1 = balls.at(i).getPosition();
      auto pos2 = balls.at(j).getPosition();

      double dist = vectoroperations::magnitude(pos1 - pos2);
      EXPECT_GE(dist, 2 * radius - constants::epsilon);

    }
  }
}


TEST(BallSimulator, constuctor_no_balls) {
  EXPECT_THROW((BallSimulator{0, 10, 0, 1, Vector{1000, 1000}}),
               std::invalid_argument);
}

TEST(BallSimulator, constuctor_non_positive_radius) {
  EXPECT_THROW((BallSimulator{10, 0, 1, 1, Vector{1000, 1000}}),
               std::invalid_argument);
  EXPECT_THROW((BallSimulator{10, -10, 1, 1, Vector{1000, 1000}}),
               std::invalid_argument);
}


TEST(BallSimulator, constuctor_non_positive_time) {
  EXPECT_THROW((BallSimulator{10, 3, 1, 0, Vector{1000, 1000}}),
               std::invalid_argument);
  EXPECT_THROW((BallSimulator{10, 3, 1, -1, Vector{1000, 1000}}),
               std::invalid_argument);
}


TEST(BallSimulator, constuctor_too_many_still_balls) {
  EXPECT_THROW((BallSimulator{9, 3, 10, 10, Vector{1000, 1000}}),
               std::invalid_argument);
}


TEST(BallSimulator, constuctor_too_many_balls) {
  EXPECT_THROW((BallSimulator{3, 60, 1, 10, Vector{100, 100}}),
               std::runtime_error);
}




TEST(BallSimulator, simulate_with_zero_dt_zero_move) {
  BallSimulator cluster{3, 10, 0, 5, Vector{800, 600}};
  auto before = cluster.getBalls();

  cluster.simulate(0);

  auto after = cluster.getBalls();

  for (size_t i = 0; i < before.size(); ++i) {
    EXPECT_EQ(before.at(i).getPosition().x, after.at(i).getPosition().x);
    EXPECT_EQ(before.at(i).getPosition().y, after.at(i).getPosition().y);
  }
}
