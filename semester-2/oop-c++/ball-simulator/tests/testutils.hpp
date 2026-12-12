
#include "../include/Ball.hpp"


inline auto makeTestBall() -> Ball {
  return Ball{Vector{0, 0}, 10, Vector{0, 0}, InfectionStatus::Healthy, 1};
}