#pragma once

#include <string>
#include <fstream>
#include "BallSimulator.hpp"

class SimulationFileHandler {
private:
  std::string basePath;
  std::ofstream writeStateStream;

public:
  SimulationFileHandler(const std::string &basePath);
  ~SimulationFileHandler();

  SimulationFileHandler(const SimulationFileHandler &other) = delete;
  SimulationFileHandler(SimulationFileHandler&& other) = delete;
  auto operator=(const SimulationFileHandler &other) -> SimulationFileHandler& = delete;
  auto operator=(SimulationFileHandler&& other) -> SimulationFileHandler& = delete;

  auto readConfig() const -> std::tuple<unsigned int, unsigned int>;
  auto initializeCSVFile() -> void;
  auto writeState(const BallSimulator &cluster) -> void;
};