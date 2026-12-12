#include "../include/collisionutils.hpp"
#include "../include/constants.hpp"

#include <algorithm>
#include <cmath>

auto collisionutils::calculateVelocityInColision(
    const Ball &self, const Ball &other) -> Vector {

  Vector deltaVel = self.getVelocityVector() - other.getVelocityVector();
  Vector deltaPos = self.getPosition() - other.getPosition();

  double numerator = vectoroperations::scalarProduct(deltaVel, deltaPos);
  double denominator = vectoroperations::scalarProduct(deltaPos, deltaPos);

  if (std::abs(denominator) < constants::epsilon) {
    return self.getVelocityVector();
  }

  auto subtrahend = numerator / denominator * deltaPos;

  return self.getVelocityVector() - subtrahend;
}



auto collisionutils::calculateNewPositionOutOfWall(
    double param, const Vector &prevPos, const Vector &currentPos) -> Vector {

  double x = param * currentPos.x + (1 - param) * prevPos.x;
  double y = param * currentPos.y + (1 - param) * prevPos.y;


  double dx = currentPos.x - prevPos.x;
  double dy = currentPos.y - prevPos.y;

  if (std::abs(dx) > constants::epsilon) {
    if (dx > 0) {
      x -= constants::epsilon;
    } else {
      x += constants::epsilon;
    }
  }

  if (std::abs(dy) > constants::epsilon) {
    if (dy > 0) {
      y -= constants::epsilon;
    } else {
      y += constants::epsilon;
    }
  }
  return Vector{x,y};
}



auto collisionutils::solveCollisionTime(double a, double b, double c,
                                        double dt) -> std::optional<double> {

  if (std::abs(a) < constants::epsilon) {
      if (std::abs(b) < constants::epsilon) {
          if (std::abs(c) < constants::epsilon) {
              return 0;
          } else {
              return std::nullopt;
          }
      }
      double t = -c / b;
      if (t >= 0 && t <= dt) return t;
      return std::nullopt;
  }

  double delta = b*b - 4*a*c;
  if (delta < 0)
      return std::nullopt;

  double sqrtOfDelta = std::sqrt(delta);
  double t1 = (-b - sqrtOfDelta) / (2*a);
  double t2 = (-b + sqrtOfDelta) / (2*a);

  if (t1 >= 0 && t1 <= dt) return t1;
  if (t2 >= 0 && t2 <= dt) return t2;
  return std::nullopt;
}




auto collisionutils::buildSpatialGrid(const std::vector<Ball> &balls,
                                        const Vector &windowSize)
    -> std::vector<std::vector<int>> {

  if (balls.empty() || windowSize.x<= 0 || windowSize.y <=0) {
    return {};
  }

  double radius = balls.at(0).getRadius();
  const int cellSize = static_cast<int>(radius * constants::spatial_cell_factor);
  int cellsX = windowSize.x / cellSize;
  int cellsY = windowSize.y / cellSize;

  if (cellsX < 0 || cellsY < 0) {
    return {};
  }


  std::vector<std::vector<int>> grid (cellsX * cellsY);

  if (cellsX == 0 || cellsY == 0) {
    grid = std::vector<std::vector<int>>(1);
    for (size_t i = 0; i < balls.size(); i++) {
      grid.at(0).push_back(i);
    }
    return grid;
  }

  for (size_t i = 0; i < balls.size(); i++) {
    auto position = balls.at(i).getPosition();

    double left = position.x - radius;
    double top = position.y - radius;
    double right = position.x + radius;
    double bottom = position.y + radius;

    int leftCell = std::max(0, static_cast<int>(left / cellSize));
    int topCell = std::max(0, static_cast<int>(top / cellSize));
    int rightCell = std::min(static_cast<int>(cellsX) - 1, static_cast<int>(right / cellSize));
    int bottomCell = std::min(static_cast<int>(cellsY) - 1, static_cast<int>(bottom / cellSize));


    for (int y = topCell; y <= bottomCell; y++) {
      for (int x = leftCell; x <= rightCell; x++) {
        int cellIndex = y * cellsX + x;
        grid.at(cellIndex).push_back(i);
      }
    }
  }
  return grid;
}
