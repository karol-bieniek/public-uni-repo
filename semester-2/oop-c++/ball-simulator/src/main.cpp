#include "../include/collisionutils.hpp"
#include "../include/BallSimulator.hpp"
#include "../include/Ball.hpp"
#include "../include/Vector.hpp"
#include "../include/SimulationFileHandler.hpp"

#include <algorithm>
#include <cstdio>
#include <iostream>

#include <cmath>

#include <ostream>
#include <vector>
#include <unistd.h>


auto endOfSimulation(const std::vector<Ball> &balls) -> bool {
  bool isAnyInfected = std::ranges::any_of(balls, [&](const auto &ball) {
    return ball.getInfectionStatus() == InfectionStatus::Infected;
  });

  return isAnyInfected;
}


int main() {

  std::cout << "start" << std::endl;
  auto fileHandler = SimulationFileHandler(std::string(PROJECT_SOURCE_DIR));

  auto [allBalls, unmovedBalls] = fileHandler.readConfig();
  auto simulator =
      BallSimulator{allBalls, 10,
                  unmovedBalls, 10, Vector{800, 600}};


  fileHandler.initializeCSVFile();
  while (endOfSimulation(simulator.getBalls())) {
    fileHandler.writeState(simulator);
    simulator.simulate(0.1);
  }

  return 0;
}

