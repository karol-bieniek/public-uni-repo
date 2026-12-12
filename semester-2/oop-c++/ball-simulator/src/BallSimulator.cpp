#include "../include/BallSimulator.hpp"
#include "../include/CollisionHandler.hpp"
#include "../include/randomutils.hpp"
#include "../include/constants.hpp"


#include <cmath>
#include <stdexcept>
#include <utility>
#include <vector>






BallSimulator::BallSimulator(unsigned int totalBallCount, double radius,
                         unsigned int immobileBallCount, double time,
                         const Vector &windowSize)
    : collisionHandler{windowSize} {

  if (totalBallCount <= 0 || radius <= 0 || immobileBallCount < 0 || time <= 0) {
    throw std::invalid_argument("Wrong input values");
  }

  if (immobileBallCount > totalBallCount) {
    throw std::invalid_argument("More immobile balls than all balls");
  }

  const double ballSpace = ceil(2 * radius + constants::margin);
  double x = ballSpace;
  double y = ballSpace;


  while (totalBallCount > 0) {
    while (x + radius + constants::margin <= windowSize.x && totalBallCount > 0) {
      auto randVec = randomutils::generateRandomVector(constants::vectorRange.first, constants::vectorRange.second);
      auto ball = Ball{randVec, radius,  Vector{x, y},
                       InfectionStatus::Healthy, time};
      balls.push_back(std::move(ball));
      x += ballSpace;
      totalBallCount--;
    }
    x = ballSpace;
    y += ballSpace;
    if (y + radius + constants::margin > windowSize.y) {
      throw std::runtime_error("Too many balls");
    }
  }
  auto ballIdx = randomutils::randomIndex(balls.size());
  balls.at(ballIdx).setInfectionStatus(InfectionStatus::Infected);

  unsigned int moved = 0;
  while (moved < immobileBallCount) {
    auto idx = randomutils::randomIndex(balls.size());
    if (balls.at(idx).getVelocityVector() != Vector{0,0}) {
      balls.at(idx).setVelocityVector({0,0});
      moved++;
    }
  }
}


auto BallSimulator::getBalls() const -> const std::vector<Ball> & {
  return balls;
}


auto BallSimulator::moveAllBalls(double dt) -> void {
  for (Ball &ball : balls) {
    ball.move(dt);
  }
}


auto BallSimulator::updateAllStatus() -> void {
  for (Ball &ball : balls) {
    ball.updateStatus();
  }
}



auto BallSimulator::simulate(double dt) -> void {
  collisionHandler.handleWallCollisions(balls, dt);
  collisionHandler.handleBallsCollisions(balls, dt);

  updateAllStatus();
  moveAllBalls(dt);
}



auto operator<<(std::ostream &os,
                const BallSimulator &cluster) -> std::ostream & {
  for (const auto &ball : cluster.getBalls()) {
    os << ball << "\n";
  }
  return os;
}

