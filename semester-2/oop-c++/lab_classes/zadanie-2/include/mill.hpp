#pragma once

#include <vector>
#include "ore.hpp"

class Mill {

  unsigned int maximalWeight;
  unsigned int currentWeight;
  std::vector<Ore> ores;


public:
  Mill(const unsigned int maxWeight, const std::vector<Ore> &metalOres);
  Mill(const unsigned int maxWeight);

  auto getMaximalWeight() const -> unsigned int;
  auto getCurrentWeight() const -> unsigned int;
  auto getOres() const -> const std::vector<Ore>&;

  auto addOre(const Ore& newOre) -> void;
};

auto energyUsage(unsigned int mass) -> int;