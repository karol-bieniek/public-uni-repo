#pragma once

#include <string>

struct Ore {
    unsigned int mass;
    std::string name;

    Ore(const unsigned int mass, const std::string &name);
  };
auto operator==(const Ore& ore1, const Ore& ore2) -> bool;
