#include "Ball.hpp"
#include "Vector.hpp"
#include <vector>
#include <optional>

namespace collisionutils {
  auto calculateVelocityInColision(const Ball &self, const Ball &other) -> Vector;
  auto calculateNewPositionOutOfWall(double param, const Vector &prevPos,
                                     const Vector &currentPos) -> Vector;
  auto solveCollisionTime(double a, double b, double c,
                          double dt) -> std::optional<double>;
  auto
  buildSpatialGrid(const std::vector<Ball> &balls,
                   const Vector &windowSize) -> std::vector<std::vector<int>>;

  }



