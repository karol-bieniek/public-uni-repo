#include "../include/FileRAII.hpp"

#include <cstdio>
#include <cstdlib>

#include <stdexcept>
#include <string>



FileRAII::FileRAII(const std::string &path, Mode mode) : openMode{mode} {
  file = std::fopen(path.c_str(), modeToStr(mode).c_str());
  if (!file) {
    throw std::runtime_error("Could not open file");
  }
}


FileRAII::FileRAII(FileRAII &&source) : file{source.file}, openMode{source.openMode} {
  source.file = nullptr;
}

auto FileRAII::operator=(FileRAII &&source) -> FileRAII & {

  if (this->file != source.file) {
    if (file) {
      std::fclose(file);
  }
    this->file = source.file;
    this->openMode = source.openMode;

    source.file = nullptr;
  }

  return *this;
}

auto FileRAII::read() const -> std::string {
  if (openMode != Mode::Read && openMode != Mode::ReadAppend) {
    throw std::logic_error("Cannot read in non read mode");
  }

  fseek(file, 0, SEEK_END);
  long size = ftell(file);
  rewind(file);

  std::string content(size, '\0');
  fread(content.data(), 1, size, file);

  return content;
}



auto FileRAII::write(const std::string &content) -> void {
  if (openMode != Mode::Write && openMode != Mode::Append && openMode != Mode::ReadAppend) {
    throw std::logic_error("Cannot write in non write mode");
  }

  if (openMode == Mode::Write) {
    std::rewind(file);
  } else {
    std::fseek(file, 0, SEEK_END);
  }


  auto written = std::fwrite(content.data(), 1, content.size(), file);

  if (written != content.size()) {
    throw std::runtime_error("Failed to write all content to file");
  }
}


FileRAII::~FileRAII() {
  if (file) {
    std::fclose(file);
    file = nullptr;
  }
}




auto modeToStr(Mode mode) -> std::string {
  switch (mode) {
  case Mode::Read:
    return "r";
  case Mode::Write:
    return "w";
  case Mode::Append:
    return "a";
  case Mode::ReadAppend:
    return "a+";
  }
  throw std::invalid_argument("Incorrect mode");
}
