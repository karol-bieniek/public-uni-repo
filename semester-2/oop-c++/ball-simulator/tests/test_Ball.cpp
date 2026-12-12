#include "../include/Ball.hpp"
#include "gtest/gtest.h"

#include <sstream>
#include <stdexcept>



TEST(Ball, constuctor_with_infection) {
  auto ball = Ball{Vector{15, 15}, 20, Vector{100, 100},
                       InfectionStatus::Infected, 100};
  EXPECT_EQ(ball.getVelocityVector(), (Vector{15, 15}));
  EXPECT_EQ(ball.getRadius(), 20);
  EXPECT_EQ(ball.getPosition(), (Vector{100, 100}));
  EXPECT_EQ(ball.getInfectionStatus(), InfectionStatus::Infected);
  EXPECT_TRUE(ball.getFrameCounter().isActive());
}


TEST(Ball, constuctor_without_infection) {
  auto ball = Ball{Vector{15, 15}, 20, Vector{100, 100},
                       InfectionStatus::Healthy, 100};
  EXPECT_EQ(ball.getVelocityVector(), (Vector{15, 15}));
  EXPECT_EQ(ball.getRadius(), 20);
  EXPECT_EQ(ball.getPosition(), (Vector{100, 100}));
  EXPECT_EQ(ball.getInfectionStatus(), InfectionStatus::Healthy);
  EXPECT_FALSE(ball.getFrameCounter().isActive());
}



TEST(Ball, constructor_negative_radius) {
  EXPECT_THROW(
      (Ball{Vector{15, 15}, -20, Vector{10, 10},
            InfectionStatus::Infected, 10}),
      std::invalid_argument);
}



TEST(Ball, constructor_negative_time) {
  EXPECT_THROW(
      (Ball{Vector{15, 15}, 20, Vector{100, 100},
            InfectionStatus::Infected, -10}),
      std::invalid_argument);
}



TEST(Ball, set_infection_status) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  EXPECT_EQ(ball.getInfectionStatus(), InfectionStatus::Healthy);
  EXPECT_FALSE(ball.getFrameCounter().isActive());

  ball.setInfectionStatus(InfectionStatus::Infected);
  EXPECT_EQ(ball.getInfectionStatus(), InfectionStatus::Infected);
  EXPECT_TRUE(ball.getFrameCounter().isActive());

  ball.setInfectionStatus(InfectionStatus::AfterInfection);
  EXPECT_EQ(ball.getInfectionStatus(), InfectionStatus::AfterInfection);
  EXPECT_TRUE(ball.getFrameCounter().isActive());
}


TEST(Ball, set_velocity_vector) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  EXPECT_EQ(ball.getVelocityVector(), (Vector{5, 5}));
  ball.setVelocityVector(Vector{1, 1});
  EXPECT_EQ(ball.getVelocityVector(), (Vector{1, 1}));
}


TEST(Ball, set_position_vector) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  ball.setPosition(Vector{10, 20});
  EXPECT_EQ(ball.getPosition().x, 10);
  EXPECT_EQ(ball.getPosition().y, 20);
}

TEST(Ball, set_position_digits) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  ball.setPosition(10, 20);
  EXPECT_EQ(ball.getPosition().x, 10);
  EXPECT_EQ(ball.getPosition().y, 20);
}

TEST(Ball, set_position_negative) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  ball.setPosition(0, -20);
  EXPECT_EQ(ball.getPosition().x, 0);
  EXPECT_EQ(ball.getPosition().y, -20);

  ball.setPosition(Vector{-10, 20});
  EXPECT_EQ(ball.getPosition().x, -10);
  EXPECT_EQ(ball.getPosition().y, 20);
}



TEST(Ball, update_status) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  EXPECT_EQ(ball.getInfectionStatus(), InfectionStatus::Healthy);
  ball.setInfectionStatus(InfectionStatus::Infected);
  EXPECT_TRUE(ball.getFrameCounter().isActive());

  ball.updateStatus();
  EXPECT_EQ(ball.getInfectionStatus(), InfectionStatus::Infected);
}


TEST(Ball, os_operatos) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  std::stringstream ss;
  ss << ball;
  EXPECT_EQ(ss.str(), "10,10,5,Healthy");
}


TEST(Ball, move) {
  auto ball = Ball{Vector{5, 5}, 5, Vector{10, 10},
                       InfectionStatus::Healthy, 1};;
  EXPECT_EQ(ball.getPosition(), (Vector{10, 10}));

  ball.move(10);
  EXPECT_EQ(ball.getPosition(), (Vector{60, 60}));

  ball.setVelocityVector(Vector{-5,0});
  ball.move(1);
  EXPECT_EQ(ball.getPosition(), (Vector{55, 60}));


  ball.setVelocityVector(Vector{0,-5});
  ball.move(1);
  EXPECT_EQ(ball.getPosition(), (Vector{55, 55}));
}


