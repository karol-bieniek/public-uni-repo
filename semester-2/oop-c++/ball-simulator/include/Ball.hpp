#pragma once

#include "Vector.hpp"
#include "FrameCounter.hpp"
#include <ostream>

enum class InfectionStatus {Healthy, Infected, AfterInfection};


class Ball {

private:
  Vector velocityVector;
  double radius;
  Vector position;
  InfectionStatus infectionStatus;
  FrameCounter frameCounter;

public:
  Ball(const Vector &newVelocityVector, double newRadius,
       const Vector &newPosition, InfectionStatus infectionStatus, double infectionTime);
  Ball();


  auto getVelocityVector() const  -> const Vector&;
  auto getInfectionStatus() const  -> InfectionStatus;
  auto getFrameCounter() const  -> const FrameCounter &;
  auto getPosition() const -> const Vector &;
  auto getRadius() const -> double;


  auto setInfectionStatus(InfectionStatus newInfectionStatus) -> void;
  auto setVelocityVector(const Vector &newVector) -> void;
  auto setPosition(const Vector &newPosition) -> void;
  auto setPosition(double x, double y) -> void;


  auto updateStatus() -> void;
  auto move(double dt) -> void;
};

  auto operator<<(std::ostream& os, const Ball &ball) -> std::ostream&;