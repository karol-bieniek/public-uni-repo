#include "gtest/gtest.h"
#include <vector>
#include "../include/CollisionHandler.hpp"
#include "../include/constants.hpp"
#include "Vector.hpp"

#include <cmath>



#include "testutils.hpp"



TEST(CollisionHandler, wall_collision_left_wall_collision) {
  CollisionHandler handler(Vector{100, 100});
  auto balls = std::vector<Ball> {};
  balls.push_back(makeTestBall());

  balls.at(0).setPosition(Vector{5, 50});
  balls.at(0).setVelocityVector(Vector{-10, 0});

  handler.handleWallCollisions(balls, 1);

  EXPECT_NEAR(balls.at(0).getPosition().x, 10, 1e-7);
  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().x, 10);
}

TEST(CollisionHandler, wall_collision_top_wall_collision) {
  CollisionHandler handler(Vector{200, 200});
  auto balls = std::vector<Ball> {};
  balls.push_back(makeTestBall());

  balls.at(0).setPosition(Vector{100, 5});
  balls.at(0).setVelocityVector(Vector{0, -20});

  handler.handleWallCollisions(balls, 1);

  EXPECT_NEAR(balls.at(0).getPosition().y, 10, 1e-7);
  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().y, 20);
}

TEST(CollisionHandler, wall_collision_no_collision) {
  CollisionHandler handler(Vector{100, 100});
  auto balls = std::vector<Ball> {};
  balls.push_back(makeTestBall());

  balls.at(0).setPosition(Vector{50, 50});
  balls.at(0).setVelocityVector(Vector{5, 5});

  handler.handleWallCollisions(balls, 0.5);

  EXPECT_NEAR(balls.at(0).getPosition().x, 50, 1e-7);
  EXPECT_NEAR(balls.at(0).getPosition().y, 50, 1e-7);
  EXPECT_NEAR(balls.at(0).getVelocityVector().x, 5, 1e-7);
  EXPECT_NEAR(balls.at(0).getVelocityVector().y, 5, 1e-7);
}



TEST(CollisionHandler, wall_collision_right_wall_collision) {
  CollisionHandler handler(Vector{100, 100});
  auto balls = std::vector<Ball> {};
  balls.push_back(makeTestBall());

  balls.at(0).setPosition(Vector{95, 50});
  balls.at(0).setVelocityVector(Vector{15, 0});

  handler.handleWallCollisions(balls, 1);


  EXPECT_NEAR(balls.at(0).getPosition().x, 90, constants::epsilon);
  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().x, -15);
}

TEST(CollisionHandler, wall_collision_bottom_wall_collision) {
  CollisionHandler handler(Vector{200, 200});
  auto balls = std::vector<Ball> {};
  balls.push_back(makeTestBall());

  balls.at(0).setPosition(Vector{100, 195});
  balls.at(0).setVelocityVector(Vector{0, 25});


  handler.handleWallCollisions(balls, 1);

  EXPECT_NEAR(balls.at(0).getPosition().y, 190, 1e-7);
  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().y, -25);
}




TEST(CollisionHandler, wall_collision_too_small_dt) {
  CollisionHandler handler(Vector{100, 100});
  auto balls = std::vector<Ball> {};
  balls.push_back(makeTestBall());

  balls.at(0).setPosition(Vector{5, 5});
  balls.at(0).setVelocityVector(Vector{-10, -10});

  double dt = constants::epsilon / 2;
  handler.handleWallCollisions(balls, dt);

  EXPECT_DOUBLE_EQ(balls.at(0).getPosition().x, 5);
  EXPECT_DOUBLE_EQ(balls.at(0).getPosition().y, 5);
  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().x, -10);
  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().y, -10);
}


TEST(CollisionHandler, ball_collision_chage_velocity) {
  CollisionHandler handler(Vector{200, 200});
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector{40, 100});
  ball1.setVelocityVector(Vector{10, 0});
  ball2.setPosition(Vector{60, 100});
  ball2.setVelocityVector(Vector{-10, 0});

  auto balls = std::vector<Ball>{ball1, ball2};
  handler.handleBallsCollisions(balls, 1);


  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().x, -10);
  EXPECT_DOUBLE_EQ(balls.at(1).getVelocityVector().x, 10);
  EXPECT_DOUBLE_EQ(balls.at(0).getPosition().x, 30);
  EXPECT_DOUBLE_EQ(balls.at(1).getPosition().x, 70);
}


TEST(CollisionHandler, ball_collision_no_collision) {
  CollisionHandler handler(Vector{200, 200});
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector{50, 50});
  ball1.setVelocityVector(Vector{10, 0});
  ball2.setPosition(Vector{100, 100});
  ball2.setVelocityVector(Vector{0, 10});

  auto balls = std::vector<Ball>{ball1, ball2};
  handler.handleBallsCollisions(balls, 1);

  EXPECT_DOUBLE_EQ(balls.at(0).getPosition().x, 50);
  EXPECT_DOUBLE_EQ(balls.at(0).getPosition().y, 50);
  EXPECT_DOUBLE_EQ(balls.at(1).getPosition().x, 100);
  EXPECT_DOUBLE_EQ(balls.at(1).getPosition().y, 100);
}


TEST(CollisionHandler, ball_collision_resolve_overlap) {
  CollisionHandler handler(Vector{200, 200});
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector{100, 100});
  ball2.setPosition(Vector{100, 100});
  ball1.setVelocityVector(Vector{5, 0});
  ball2.setVelocityVector(Vector{-5, 0});

  auto balls = std::vector<Ball>{ball1, ball2};
  handler.handleBallsCollisions(balls, 0.1);

  auto deltaPos = balls.at(0).getPosition() - balls.at(1).getPosition();
  double dist = vectoroperations::magnitude(deltaPos);
  EXPECT_DOUBLE_EQ(dist, balls.at(0).getRadius() + balls.at(1).getRadius());
}


TEST(CollisionHandler, change_infection_infected_and_healthy) {
  CollisionHandler handler(Vector{200, 200});
  auto infected = makeTestBall();
  auto healthy = makeTestBall();

  infected.setInfectionStatus(InfectionStatus::Infected);
  infected.setPosition(Vector{50, 50});
  healthy.setPosition(Vector{45, 45});

  auto balls = std::vector<Ball>{infected, healthy};
  handler.handleBallsCollisions(balls, 1);
  EXPECT_EQ(balls.at(1).getInfectionStatus(), InfectionStatus::Infected);
}


TEST(CollisionHandler, change_infection_no_chang_with_after_infection) {
  CollisionHandler handler(Vector{200, 200});
  auto after = makeTestBall();
  auto healthy = makeTestBall();

  after.setInfectionStatus(InfectionStatus::AfterInfection);
  healthy.setPosition(Vector{10, 10});
  after.setPosition(Vector{10, 10});

  auto balls = std::vector<Ball>{after, healthy};
  handler.handleBallsCollisions(balls, 0);
  EXPECT_EQ(balls.at(1).getInfectionStatus(), InfectionStatus::Healthy);
}




TEST(CollisionHandler, ball_collision_zero_dt) {
  CollisionHandler handler(Vector{200,200});
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();


  ball1.setPosition(Vector{40, 100});
  ball1.setVelocityVector(Vector{10, 0});

  ball2.setPosition(Vector{60, 100});
  ball2.setVelocityVector(Vector{-10, 0});

  auto balls = std::vector<Ball>{ball1,ball2};
  handler.handleBallsCollisions(balls, 0);

  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().x,10);
  EXPECT_DOUBLE_EQ(balls.at(1).getVelocityVector().x,-10);
}



TEST(CollisionHandler, ball_collision_same_positions) {
  CollisionHandler handler(Vector{200, 200});
  auto ball1 = makeTestBall();
  auto ball2 = makeTestBall();

  ball1.setPosition(Vector{100, 100});
  ball2.setPosition(Vector{100, 100});

  ball1.setVelocityVector(Vector{5, 3});
  ball2.setVelocityVector(Vector{-2, 4});

  auto balls = std::vector<Ball>{ball1, ball2};

  handler.handleBallsCollisions(balls, 0.5);


  auto deltaPos = balls.at(0).getPosition() - balls.at(1).getPosition();
  double dist = vectoroperations::magnitude(deltaPos);
  EXPECT_GT(dist, 0);

  double expected = balls.at(0).getRadius() + balls.at(1).getRadius();
  EXPECT_DOUBLE_EQ(dist, expected);


  bool changed =
    balls.at(0).getVelocityVector() != Vector{5, 3} ||
    balls.at(0).getVelocityVector() != Vector{-2, 4};
  EXPECT_TRUE(changed);
}



TEST(CollisionHandler, ball_collision_no_tunneling) {
  CollisionHandler handler(Vector{500, 200});
  auto fast = makeTestBall();
  auto slow = makeTestBall();

  fast.setPosition(Vector{170, 100}); fast.setVelocityVector(Vector{300, 0});
  slow.setPosition(Vector{200, 100}); slow.setVelocityVector(Vector{0, 0});
  auto balls = std::vector<Ball>{fast, slow};

  EXPECT_LT(balls.at(0).getPosition().x, balls.at(1).getPosition().x);

  handler.handleBallsCollisions(balls, 1);

  EXPECT_DOUBLE_EQ(balls.at(0).getVelocityVector().x, 0);
  EXPECT_DOUBLE_EQ(balls.at(1).getVelocityVector().x, 300);

  EXPECT_LT(balls.at(0).getPosition().x, balls.at(1).getPosition().x);
}
