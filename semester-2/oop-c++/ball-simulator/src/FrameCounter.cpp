#include "../include/FrameCounter.hpp"
#include <stdexcept>


FrameCounter::FrameCounter(unsigned int frameLimit)
    : frameLimit{frameLimit}, currentValue{0}, active{false} {
  if (frameLimit <= 0) {
    throw std::invalid_argument("Frame limit must be positive");
  }
}



auto FrameCounter::startCounting() -> void {
  if (!active) {
    active = true;
    currentValue = 0;
  } else {
    throw std::logic_error("Counter is already counting");
  }
}


auto FrameCounter::getValue() const -> unsigned int { return currentValue; }
auto FrameCounter::isActive() const -> bool { return active; }
auto FrameCounter::isElapsed() const -> bool {
  return currentValue >= frameLimit;
}


auto FrameCounter::update() -> void {
  if (active) {
    currentValue++;
  } else {
    throw std::logic_error("Counter is not activated");
  }
}


auto FrameCounter::reset() -> void {
  active = false;
  currentValue = 0;
}

