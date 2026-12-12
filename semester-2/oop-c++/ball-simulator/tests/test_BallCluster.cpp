#include "../include/BallCluster.hpp"
#include "../include/constants.hpp"
#include "Vector.hpp"
#include "gtest/gtest.h"
#include <stdexcept>
#include <vector>




///// Kolizje na ścianach

//DOROBIĆ!!!!!!!!!!!!!!!

///

TEST(BallCluster, constructor) {
  auto cluster = BallCluster{5, 10, 2, 1, Vector{1000, 1000}};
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
      EXPECT_TRUE(ball.getInfectionTimer().isRunning());
    } else {
      EXPECT_FALSE(ball.getInfectionTimer().isRunning());
      EXPECT_FALSE(ball.getInfectionTimer().isExpired());
    }
  }

  EXPECT_EQ(infectedCount, 1);
  EXPECT_EQ(stationaryCount, 2);
}


TEST(BallCluster, construcktor_balls_placement) {
  const double radius = 5;
  BallCluster cluster(100, radius, 0, 10, Vector{1000,1000});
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


TEST(BallCluster, constuctor_no_balls) {
  EXPECT_THROW((BallCluster{0, 10, 0, 1, Vector{1000, 1000}}),
               std::invalid_argument);
}

TEST(BallCluster, constuctor_non_positive_radius) {
  EXPECT_THROW((BallCluster{10, 0, 1, 1, Vector{1000, 1000}}),
               std::invalid_argument);
  EXPECT_THROW((BallCluster{10, -10, 1, 1, Vector{1000, 1000}}),
               std::invalid_argument);
}


TEST(BallCluster, constuctor_non_positive_time) {
  EXPECT_THROW((BallCluster{10, 3, 1, 0, Vector{1000, 1000}}),
               std::invalid_argument);
  EXPECT_THROW((BallCluster{10, 3, 1, -1, Vector{1000, 1000}}),
               std::invalid_argument);
}


TEST(BallCluster, constuctor_too_many_still_balls) {
  EXPECT_THROW((BallCluster{9, 3, 10, 10, Vector{1000, 1000}}),
               std::invalid_argument);
}


TEST(BallCluster, constuctor_too_many_balls) {
  EXPECT_THROW((BallCluster{3, 60, 1, 10, Vector{100, 100}}),
               std::runtime_error);
}

