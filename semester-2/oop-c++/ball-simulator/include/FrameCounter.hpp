#pragma once



class FrameCounter {
private:
  unsigned int frameLimit;
  unsigned int currentValue;
  bool active;

public:
  FrameCounter(unsigned int frameLimit);

  auto startCounting() -> void;

  auto getValue() const -> unsigned int;
  auto isActive() const -> bool;
  auto isElapsed() const -> bool;

  auto update() -> void;
  auto reset()  -> void;
};
