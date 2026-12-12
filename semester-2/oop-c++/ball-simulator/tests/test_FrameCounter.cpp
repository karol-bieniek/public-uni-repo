#include "gtest/gtest.h"
#include <stdexcept>
#include "../include/FrameCounter.hpp"


TEST(FrameCounter, constructor_valid) {
  auto counter = FrameCounter{5};
  EXPECT_EQ(counter.getValue(), 0);
  EXPECT_FALSE(counter.isActive());
  EXPECT_FALSE(counter.isElapsed());
}

TEST(FrameCounter, construktor_zero_limit) {
  EXPECT_THROW((FrameCounter{0}), std::invalid_argument);
}


TEST(FrameCounter, start_counting_correct) {
  auto counter = FrameCounter{5};
  counter.startCounting();
  EXPECT_TRUE(counter.isActive());
  EXPECT_EQ(counter.getValue(), 0);
}

TEST(FrameCounter, start_counting_while_active) {
  auto counter = FrameCounter{5};
  counter.startCounting();
  EXPECT_THROW(counter.startCounting(), std::logic_error);
}


TEST(FrameCounter, update_increases) {
  auto counter = FrameCounter{5};
  counter.startCounting();
  counter.update();
  EXPECT_EQ(counter.getValue(), 1);
  counter.update();
  EXPECT_EQ(counter.getValue(), 2);
}

TEST(FrameCounter, update_without_start) {
  auto counter = FrameCounter{5};
  EXPECT_THROW(counter.update(), std::logic_error);
}


TEST(FrameCounter, is_elapsed_correct) {
  auto counter = FrameCounter{2};
  counter.startCounting();
  EXPECT_FALSE(counter.isElapsed());
  counter.update();
  EXPECT_FALSE(counter.isElapsed());
  counter.update();
  EXPECT_TRUE(counter.isElapsed());
}

TEST(FrameCounter, reset) {
  auto counter = FrameCounter{5};

  counter.startCounting();
  counter.update();
  counter.update();
  counter.reset();

  EXPECT_FALSE(counter.isActive());
  EXPECT_EQ(counter.getValue(), 0);
}
