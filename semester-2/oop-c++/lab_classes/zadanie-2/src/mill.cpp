#include "../include/mill.hpp"
#include <algorithm>
#include <stdexcept>
#include <cmath>


Mill::Mill(const unsigned int maxWeight, const std::vector<Ore> &metalOres)
    : maximalWeight{maxWeight}, ores{metalOres} {

    if (maxWeight <= 0) {
      throw std::invalid_argument("Maximal weight must be positive");
    }

    unsigned int oresMass{0};
    for (const Ore &ore : metalOres) {
      oresMass += ore.mass;
    }

    if (oresMass > maxWeight) {
      throw std::invalid_argument("Too many ores, thier mass is over the limit");
    } else {
      currentWeight = oresMass;
    }
}

Mill::Mill(const unsigned int maxWeight) : maximalWeight{maxWeight}, currentWeight{0}, ores{std::vector<Ore>{}} {
  if (maxWeight <= 0) {
    throw std::invalid_argument("Maximal weight must be positive");
  }
}

auto Mill::getMaximalWeight() const -> unsigned int { return maximalWeight; }
auto Mill::getCurrentWeight() const -> unsigned int { return currentWeight; }
auto Mill::getOres() const -> const std::vector<Ore>& { return ores; }



auto Mill::addOre(const Ore &newOre) -> void {

  if (currentWeight + newOre.mass > maximalWeight) {
    throw std::out_of_range("Cannot add this ore, it will be over max weigth");
  }

  auto it = std::ranges::find(ores, newOre);
  if (it != ores.end()) {
    it->mass += newOre.mass;
  } else {
    ores.push_back(newOre);
  }
  currentWeight += newOre.mass;
}

auto energyUsage(unsigned int mass) -> int { return std::pow(mass, 2); }



