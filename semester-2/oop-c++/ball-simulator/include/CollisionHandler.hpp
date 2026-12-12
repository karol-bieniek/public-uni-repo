#pragma once
#include "Vector.hpp"
#include "Ball.hpp"
#include <vector>


class CollisionHandler {
private:
  Vector windowSize;

  auto wallCollision(Ball &ball, double dt) -> void;
  auto ballCollision(Ball &ball1, Ball &ball2, double dt) -> bool;
  auto changeInfection(Ball &ball1, Ball &ball2) -> void;

public:
  CollisionHandler(const Vector &windowSize);

  auto handleWallCollisions(std::vector<Ball> &balls, double dt) -> void;
  auto handleBallsCollisions(std::vector<Ball> &balls, double dt) -> void;
};







