#include "../include/ore.hpp"
#include <stdexcept>



Ore::Ore(const unsigned int oreMass, const std::string &oreName)
    : mass{oreMass}, name{oreName} {
  if (oreMass <= 0) {
    throw std::invalid_argument("Mass must be positive");
  }
}

auto operator==(const Ore& ore1, const Ore& ore2) -> bool{
  return ore1.name==ore2.name;
}
