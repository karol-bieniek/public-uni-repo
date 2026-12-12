#include <print>
#include <vector>
#include "../include/mill.hpp"


const std::vector<Ore> ORES {Ore{15, "Iron"}, Ore{20, "Silver"}};
auto xd(auto x) {
  return x;
}
auto main() -> int {


  auto ore = Ore{30, "Gold"};
  auto mill = Mill{200, ORES};
  mill.addOre(ore);
  ore.mass = 100;
  std::println("dasd");


  return 0;
}
