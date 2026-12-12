
#include <gtest/gtest.h>
#include <stdexcept>
#include "../include/ore.hpp"



TEST(ore, negative_zero_mass) {
    EXPECT_THROW((Ore{0, "Silver"}), std::invalid_argument);
}

TEST(ore, operator_double_eq) {
    auto ore1 = Ore{20, "Iron"};
    auto ore2 = Ore{30, "Iron"};
    auto ore3 = Ore{20, "Silver"};
    EXPECT_TRUE(ore1 == ore2);
    EXPECT_FALSE(ore1==ore3);
}

