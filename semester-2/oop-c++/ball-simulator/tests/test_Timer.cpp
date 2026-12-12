#include "gtest/gtest.h"
#include <chrono>
#include <stdexcept>
#include "../include/Timer.hpp"


TEST(Timer, default_constructor) {
  auto timer = Timer{};  // domyślnie 1s
  timer.startTimer();
  std::this_thread::sleep_for(std::chrono::milliseconds(1100));
  EXPECT_TRUE(timer.isExpired());
}


TEST(Timer, constructor_invalid_time) {
  EXPECT_THROW((Timer{-20}), std::invalid_argument);
  EXPECT_THROW((Timer{-1}), std::invalid_argument);
}


TEST(Timer, not_runned) {
  auto timer = Timer{20};
  EXPECT_FALSE(timer.isRunning());
  EXPECT_FALSE(timer.isExpired());
  EXPECT_THROW(timer.checkDuration(), std::logic_error);
}

TEST(Timer, running) {
  auto timer = Timer{1};
  timer.startTimer();
  EXPECT_TRUE(timer.isRunning());
  EXPECT_LT(timer.checkDuration().count(), 1);
  std::this_thread::sleep_for(std::chrono::seconds(1));
  EXPECT_TRUE(timer.isExpired());
}

TEST(Timer, start_twice) {
  auto timer = Timer{5};
  timer.startTimer();
  EXPECT_THROW(timer.startTimer(), std::logic_error);
}


TEST(Timer, check_duration) {
    auto timer = Timer {0.5};
    timer.startTimer();
    auto time1 = timer.checkDuration();
    std::this_thread::sleep_for(std::chrono::milliseconds(100));
    auto time2 = timer.checkDuration();
    EXPECT_GT(time2.count(), time1.count());
}

TEST(Timer, expired_at_boundary) {
  auto timer= Timer{0.2};
  timer.startTimer();
  std::this_thread::sleep_for(std::chrono::milliseconds(200));
  EXPECT_TRUE(timer.isExpired());
}




TEST(Timer, reset) {
  auto timer = Timer{10};
  EXPECT_FALSE(timer.isRunning());
  timer.startTimer();
  EXPECT_NO_THROW(timer.checkDuration());
  timer.reset();
  EXPECT_FALSE(timer.isRunning());
  EXPECT_THROW(timer.checkDuration(), std::logic_error);
}

TEST(Timer, reset_without_start) {
  auto timer= Timer{2};
  EXPECT_NO_THROW(timer.reset());
  EXPECT_FALSE(timer.isRunning());
  EXPECT_THROW(timer.checkDuration(), std::logic_error);
}