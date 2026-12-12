#include <algorithm>
#include <gtest/gtest.h>
#include <stdexcept>
#include <vector>
#include "../include/mill.hpp"


const std::vector<Ore> ORES {Ore{15, "Iron"}, Ore{20, "Silver"}};


TEST(constuctor, create) {
  auto mill = Mill{200, ORES};

  EXPECT_EQ(mill.getCurrentWeight(), 35);
  EXPECT_EQ(mill.getMaximalWeight(), 200);
  EXPECT_EQ(mill.getOres(), ORES);
}


TEST(constuctor, zero_max_weight) {
  EXPECT_THROW((Mill{0, ORES}), std::invalid_argument);
}


TEST(constuctor, no_ores) {
  auto mill = Mill{10};
  EXPECT_EQ(mill.getCurrentWeight(), 0);
  EXPECT_EQ(mill.getMaximalWeight(), 10);
  EXPECT_EQ(mill.getOres(), std::vector<Ore>{});
}

TEST(constuctor, too_many_ores) {
  EXPECT_THROW((Mill{20, ORES}), std::invalid_argument);
}

TEST(addOre, too_heavy_ore) {
  auto ore = Ore{30, "Tytan"};
  auto mill = Mill{50, ORES};
  EXPECT_THROW(mill.addOre(ore), std::out_of_range);
}

TEST(addOre, ore_added_new_correctly) {
  auto ore = Ore{30, "Tytan"};
  auto mill = Mill{200, ORES};
  EXPECT_EQ(mill.getCurrentWeight(), 35);
  mill.addOre(ore);
  EXPECT_EQ(mill.getCurrentWeight(), 65);

  bool isOreInMill = std::ranges::contains(mill.getOres(), ore);
  EXPECT_TRUE(isOreInMill);
}

TEST(addOre, old_ore_added_correctly) {
  auto ore = Ore{30, "Iron"};
  auto mill = Mill{200, ORES};
  EXPECT_EQ(mill.getCurrentWeight(), 35);
  mill.addOre(ore);
  EXPECT_EQ(mill.getCurrentWeight(), 65);

  Ore sumOre = mill.getOres()[0];
  EXPECT_EQ(sumOre.mass, 45);
}


TEST(energyUsage, common) {
  EXPECT_EQ(energyUsage(4), 16);
}



