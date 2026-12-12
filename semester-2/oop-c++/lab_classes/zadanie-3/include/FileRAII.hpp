#pragma once

#include <cstdio>
#include <string>

enum class Mode { Read, Write, Append, ReadAppend};


class FileRAII {
private:
  FILE *file;
  Mode openMode;

public:
  FileRAII(const std::string &path, Mode mode);

  FileRAII(const FileRAII &source) = delete;
  FileRAII(FileRAII &&source);

  auto operator=(const FileRAII &source) -> FileRAII & = delete;
  auto operator=(FileRAII &&source) -> FileRAII &;

  ~FileRAII();


  auto read() const -> std::string;
  auto write(const std::string &content) -> void;
};

auto modeToStr(Mode mode) -> std::string;