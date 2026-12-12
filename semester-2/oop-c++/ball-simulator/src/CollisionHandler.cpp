#include "../include/CollisionHandler.hpp"
#include "../include/Vector.hpp"
#include "../include/collisionutils.hpp"
#include "../include/constants.hpp"

#include <cmath>
#include <stdexcept>
#include <vector>
#include <set>




CollisionHandler::CollisionHandler(const Vector &windowSize)
    : windowSize{windowSize} {
  if (windowSize.x <= 0 || windowSize.y <= 0) {
    throw std::invalid_argument("Window size cannot be negative");
  }
}

auto CollisionHandler::wallCollision(Ball &ball,
                              double dt) -> void {

  if (dt < constants::epsilon) {
    return;
  }


  for (int i = 0; i < 2; i++) {
    auto currentPos = ball.getPosition();
    auto prevPos = currentPos - ball.getVelocityVector() * dt;

    if (currentPos.x <= ball.getRadius()) {
      auto parameter = (ball.getRadius() - prevPos.x) / (currentPos.x - prevPos.x);
      auto newPos = collisionutils::calculateNewPositionOutOfWall(parameter, prevPos, currentPos);

      ball.setVelocityVector(vectoroperations::reverseX(ball.getVelocityVector()));
      ball.setPosition(newPos);
    }

    if (currentPos.x + ball.getRadius() >= windowSize.x) {
      auto parameter = (windowSize.x - ball.getRadius() - prevPos.x) / (currentPos.x - prevPos.x);
      auto newPos = collisionutils::calculateNewPositionOutOfWall(parameter, prevPos, currentPos);

      ball.setVelocityVector(vectoroperations::reverseX(ball.getVelocityVector()));
      ball.setPosition(newPos);
    }


    if (currentPos.y <= ball.getRadius()) {
      auto parameter = (ball.getRadius() - prevPos.y) / (currentPos.y - prevPos.y);
      auto newPos = collisionutils::calculateNewPositionOutOfWall(parameter, prevPos, currentPos);

      ball.setVelocityVector(vectoroperations::reverseY(ball.getVelocityVector()));
      ball.setPosition(newPos);
    }

    if (currentPos.y + ball.getRadius() >= windowSize.y) {
      auto parameter = (windowSize.y - ball.getRadius() - prevPos.y) / (currentPos.y - prevPos.y);
      auto newPos = collisionutils::calculateNewPositionOutOfWall(parameter, prevPos, currentPos);

      ball.setVelocityVector(vectoroperations::reverseY(ball.getVelocityVector()));
      ball.setPosition(newPos);
    }
  }
}


auto CollisionHandler::handleWallCollisions(std::vector<Ball> &balls, double dt) -> void {
  for (Ball &ball : balls) {
    wallCollision(ball, dt);
  }
}



auto CollisionHandler::ballCollision(Ball &ball1, Ball &ball2, double dt) -> bool
{
    auto deltaPos = ball1.getPosition() - ball2.getPosition();
    auto deltaVel = ball1.getVelocityVector() - ball2.getVelocityVector();
    double radiusSum = ball1.getRadius() + ball2.getRadius();

    double a = vectoroperations::scalarProduct(deltaVel, deltaVel);
    double b = 2 * vectoroperations::scalarProduct(deltaPos, deltaVel);
    double c = vectoroperations::scalarProduct(deltaPos, deltaPos) - radiusSum * radiusSum;

    auto collisionTimeOpt = collisionutils::solveCollisionTime(a, b, c, dt);

    if (collisionTimeOpt.has_value()) {
        double collisionTime = collisionTimeOpt.value();

        auto collisionPos1 = ball1.getVelocityVector() * collisionTime;
        auto collisionPos2 = ball2.getVelocityVector() * collisionTime;

        ball1.setPosition(ball1.getPosition() + collisionPos1);
        ball2.setPosition(ball2.getPosition() + collisionPos2);

        auto newVel1 = collisionutils::calculateVelocityInColision(ball1, ball2);
        auto newVel2 = collisionutils::calculateVelocityInColision(ball2, ball1);

        ball1.setVelocityVector(newVel1);
        ball2.setVelocityVector(newVel2);

        double remainTime = dt - collisionTime;
        ball1.setPosition(ball1.getPosition() + newVel1 * remainTime);
        ball2.setPosition(ball2.getPosition() + newVel2 * remainTime);

        return true;
    }

    double distanceToSquare = vectoroperations::scalarProduct(deltaPos, deltaPos);
    if (distanceToSquare < radiusSum * radiusSum) {
        double distance = std::sqrt(distanceToSquare);

        auto normalVec = Vector{};
        if (distance > constants::epsilon) {
            normalVec = vectoroperations::normalize(deltaPos);
        } else {
            auto deltaVel = ball1.getVelocityVector() - ball2.getVelocityVector();
            double velLengthSquare = vectoroperations::scalarProduct(deltaVel, deltaVel);
            if (velLengthSquare > constants::epsilon) {
                normalVec = vectoroperations::normalize(deltaVel);
            } else {
                normalVec = Vector{1, 0};
            }
        }


        double overlap = radiusSum - distance;

        ball1.setPosition(ball1.getPosition() + normalVec * (overlap * 0.5));
        ball2.setPosition(ball2.getPosition() - normalVec * (overlap * 0.5));

        auto newV1 = collisionutils::calculateVelocityInColision(ball1, ball2);
        auto newV2 = collisionutils::calculateVelocityInColision(ball2, ball1);

        ball1.setVelocityVector(newV1);
        ball2.setVelocityVector(newV2);

        return true;
    }

    return false;
}




auto CollisionHandler::changeInfection(Ball &ball1, Ball &ball2) -> void {
  if (ball1.getInfectionStatus() == InfectionStatus::Infected &&
      ball2.getInfectionStatus() != InfectionStatus::AfterInfection) {
    ball2.setInfectionStatus(InfectionStatus::Infected);

  } else if (ball2.getInfectionStatus() == InfectionStatus::Infected &&
             ball1.getInfectionStatus() != InfectionStatus::AfterInfection) {
    ball1.setInfectionStatus(InfectionStatus::Infected);

  } else {
    return;
  }
}









auto CollisionHandler::handleBallsCollisions(std::vector<Ball> &balls, double dt) -> void {
  if (dt < constants::epsilon) {
    return;
  }

  auto possibleCollision = collisionutils::buildSpatialGrid(balls, windowSize);
  auto testedPairs = std::set<std::pair<int,int>> {};

  for (const auto &cell : possibleCollision) {
      for (size_t i = 0; i < cell.size(); i++) {
        for (size_t j = i + 1; j < cell.size(); j++) {

          int id1 = cell.at(i);
          int id2 = cell.at(j);

          int lower = std::min(id1, id2);
          int higher = std::max(id1, id2);

          auto key = std::make_pair(lower, higher);
          if (testedPairs.find(key) == testedPairs.end()) {
            testedPairs.insert(key);

            auto &ball1 = balls.at(cell.at(i));
            auto &ball2 = balls.at(cell.at(j));
            bool wasCollision = ballCollision(ball1, ball2, dt);
            if (wasCollision) {
              changeInfection(ball1, ball2);
            }
          }
        }
      }
  }
}

