#include "../include/FileRAII.hpp"
#include <string>
#include <print>


auto main() -> int {



  auto file = FileRAII{"testowe.txt", Mode::Append};
  file.write("XD\n");


  // std::println("{}", text);
  return 0;
}