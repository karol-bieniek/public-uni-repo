
#include "gtest/gtest.h"
#include "../include/SimulationFileHandler.hpp"
#include "../include/constants.hpp"
#include <fstream>
#include <filesystem>
#include <string>

class SimulationFileHandlerTest : public ::testing::Test {
protected:
    const std::string TMP_DIR = "test/tmp";

    auto SetUp() -> void override {
        std::filesystem::remove_all(TMP_DIR);
        std::filesystem::create_directories(TMP_DIR + "/data");
    }

    auto TearDown() -> void override {
        std::filesystem::remove_all(TMP_DIR);
    }
};

TEST_F(SimulationFileHandlerTest, construction_empty_path) {
  EXPECT_THROW((SimulationFileHandler{""}), std::invalid_argument);
}


TEST_F(SimulationFileHandlerTest, read_config_not_exist) {
  SimulationFileHandler handler(TMP_DIR);
  EXPECT_THROW(handler.readConfig(), std::runtime_error);
}


TEST_F(SimulationFileHandlerTest, read_config_invalid_content) {
  {
    std::ofstream testFile(TMP_DIR + constants::pathToConfig.data());
    testFile << "0 -1";
  }
  SimulationFileHandler handler(TMP_DIR);
  EXPECT_THROW(handler.readConfig(), std::runtime_error);
}


TEST_F(SimulationFileHandlerTest, read_config_valid_content) {
  {
    std::ofstream testFile(TMP_DIR + constants::pathToConfig.data());
    testFile << "3 2";
  }
  SimulationFileHandler handler(TMP_DIR);
  auto [allBalls, unmovedBalls] = handler.readConfig();
  EXPECT_EQ(allBalls, 5);
  EXPECT_EQ(unmovedBalls, 2);
}

