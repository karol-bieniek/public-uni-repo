#include "../include/FileRAII.hpp"
#include "gtest/gtest.h"
#include <fstream>
#include <filesystem>
#include <stdexcept>

namespace fs = std::filesystem;
const std::string content{"XD Xd xD xd"};
const std::string tempFile{"test_file.txt"};


class FileTest : public ::testing::Test {
  protected:
      std::string testFile = tempFile;

      auto SetUp() -> void override {
          std::ofstream file(testFile);
          file << content;
          file.close();
      }

      auto TearDown() -> void override {
          if (fs::exists(testFile)) {
              fs::remove(testFile);
          }
      }
  };


TEST(modeToStr, common) {
  auto str = modeToStr(Mode::Write);
  EXPECT_EQ(str, "w");
  str = modeToStr(Mode::Read);
  EXPECT_EQ(str, "r");
  str = modeToStr(Mode::Append);
  EXPECT_EQ(str, "a");
  str = modeToStr(Mode::ReadAppend);
  EXPECT_EQ(str, "a+");
}

TEST(Construktor, file_not_exist) {
  EXPECT_THROW((FileRAII{"not_exist.txt", Mode::Read}), std::runtime_error);
}


TEST_F(FileTest, read_common) {
  auto file = FileRAII{testFile, Mode::Read};
  auto readed = file.read();

  EXPECT_EQ(content, readed);
}

TEST_F(FileTest, read_wrong_mode) {
  auto file = FileRAII{testFile, Mode::Write};
  EXPECT_THROW(file.read(), std::logic_error);
}

TEST_F(FileTest, write) {
  {
  auto file = FileRAII{testFile, Mode::Write};
  file.write("xD");
  }
  auto file = FileRAII{testFile, Mode::Read};
  auto readed = file.read();
  EXPECT_EQ("xD", readed);
}

TEST_F(FileTest, write_wrong_mode) {
  auto file = FileRAII{testFile, Mode::Read};
  EXPECT_THROW(file.write("xD"), std::logic_error);
}

TEST_F(FileTest, append_read) {

  auto file = FileRAII{testFile, Mode::ReadAppend};
  file.write("xD");

  auto readed = file.read();
  EXPECT_EQ(content+"xD", readed);
}


