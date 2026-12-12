#include "../include/Ball.hpp"
#include "FrameCounter.hpp"
#include "constants.hpp"

#include <stdexcept>
#include <string>

Ball::Ball()
    : velocityVector{0, 0}, radius(1), position{0, 0},
      infectionStatus{InfectionStatus::Healthy}, frameCounter{constants::limitFPS} {}


Ball::Ball(const Vector &newVelocityVector, double newRadius,
           const Vector &newPosition, InfectionStatus infectionStatus,
           double infectionTime)
    : velocityVector{newVelocityVector}, radius{newRadius},
      position{newPosition}, infectionStatus{infectionStatus},
      frameCounter{
          static_cast<unsigned int>(infectionTime * constants::limitFPS)} {

  if (newRadius <= 0) {
    throw std::invalid_argument("Radius has to be positive!");
  }

  if (infectionTime <= 0) {
    throw std::invalid_argument("Time must be positive");
  }

  if (infectionStatus == InfectionStatus::Infected) {
    frameCounter.startCounting();
  }
}

auto Ball::getVelocityVector() const -> const Vector& { return velocityVector; }
auto Ball::getInfectionStatus() const -> InfectionStatus { return infectionStatus; }
auto Ball::getFrameCounter() const -> const FrameCounter& { return frameCounter; }
auto Ball::getPosition() const -> const Vector & { return position; }
auto Ball::getRadius() const -> double { return radius; }


auto Ball::setInfectionStatus(InfectionStatus newInfectionStatus) -> void {
  infectionStatus = newInfectionStatus;

  if (infectionStatus == InfectionStatus::Infected && !frameCounter.isActive()) {
    frameCounter.startCounting();
  }
}

auto Ball::setVelocityVector(const Vector &newVector) -> void {
  velocityVector = newVector;
}

auto Ball::setPosition(const Vector &newPosition) -> void {
  position = newPosition;
}

auto Ball::setPosition(double x, double y) -> void {
  position = Vector{x,y};
}



auto Ball::updateStatus() -> void {

  if (frameCounter.isElapsed()) {
    setInfectionStatus(InfectionStatus::AfterInfection);
    frameCounter.reset();
  } else if (frameCounter.isActive()) {
    frameCounter.update();
  }
}

auto Ball::move(double dt) -> void {
  position += velocityVector*dt;
}



auto operator<<(std::ostream &os, const Ball &ball) -> std::ostream & {
  auto infectionStr = std::string{};
  switch (ball.getInfectionStatus()) {
  case InfectionStatus::Infected:
    infectionStr = "Infected";
    break;
  case InfectionStatus::AfterInfection:
    infectionStr = "After infection";
    break;
  case InfectionStatus::Healthy:
    infectionStr = "Healthy";
    break;
  }

  os << ball.getPosition().x << "," << ball.getPosition().y << "," << ball.getRadius() << "," << infectionStr;

  return os;
}