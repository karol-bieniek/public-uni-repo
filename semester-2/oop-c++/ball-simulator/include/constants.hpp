#pragma once
#include <string_view>
#include <utility>


namespace constants {
  constexpr double epsilon = 1e-8;
  constexpr double margin = 10.0;
  constexpr int spatial_cell_factor = 4;
  constexpr std::pair<double, double> vectorRange = {-20.0, 20.0};
  constexpr int limitFPS = 60;

  constexpr std::string_view pathToCSV = "/data/simulator.csv";
  constexpr std::string_view pathToConfig = "/data/init.txt";
}