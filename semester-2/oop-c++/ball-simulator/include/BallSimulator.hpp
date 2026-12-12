#pragma once

#include "Ball.hpp"
#include "CollisionHandler.hpp"
#include <ostream>
#include <vector>


class BallSimulator {

private:
  std::vector<Ball> balls;
  CollisionHandler collisionHandler;

  auto updateAllStatus() -> void;
  auto moveAllBalls(double dt) -> void;

public:
  BallSimulator(unsigned int allBalls, double radius, unsigned int stillBalls, double time,
              const Vector &windowSize);

  auto getBalls() const -> const std::vector<Ball> &;

  auto simulate(double dt) -> void;
};


auto operator<<(std::ostream& os, const BallSimulator &cluster) -> std::ostream&;