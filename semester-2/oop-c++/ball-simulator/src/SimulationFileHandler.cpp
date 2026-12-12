#include "../include/SimulationFileHandler.hpp"
#include "../include/constants.hpp"
#include "../include/BallSimulator.hpp"

#include <fstream>
#include <stdexcept>
#include <iostream>

SimulationFileHandler::SimulationFileHandler(
    const std::string &basePath)
    : basePath{basePath} {

  if (basePath=="") {
    throw std::invalid_argument("Path cannot be empty");
  }
}


SimulationFileHandler::~SimulationFileHandler() {
  if (writeStateStream.is_open()) {
    writeStateStream.close();
  }
}

auto SimulationFileHandler::readConfig() const -> std::tuple<unsigned int, unsigned int> {
  int movedBalls = -1;
  int unmovedBalls = -1;

  std::ifstream configFile(basePath + constants::pathToConfig.data());
  if (!configFile.is_open()) {
    throw std::runtime_error("Cannot open this file!");
  }
  configFile >> movedBalls >> unmovedBalls;
  configFile.close();

  if (movedBalls <=0 || unmovedBalls <0) {
    throw std::runtime_error("Invalid configuration values read from file");
  }

  movedBalls = static_cast<unsigned int>(movedBalls);
  unmovedBalls = static_cast<unsigned int>(unmovedBalls);

  return std::tuple{movedBalls + unmovedBalls, unmovedBalls};
}


auto SimulationFileHandler::initializeCSVFile() -> void {
  writeStateStream.open(basePath + constants::pathToCSV.data());
  if (!writeStateStream.is_open()) {
    throw std::runtime_error("Cannot create this file!");
  }
  writeStateStream << "xPos,yPos,radius,infection\n";
}



auto SimulationFileHandler::writeState(const BallSimulator &cluster) -> void {
  if (!writeStateStream.is_open()) {
    throw std::runtime_error("File is not open");
  }
  writeStateStream << cluster;
}