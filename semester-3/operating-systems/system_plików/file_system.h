#include <stdint.h>
#include <stdbool.h>

#define MAX_FILES 16
#define BLOCK_SIZE 512
#define DISK_SIZE 16384


#define MAX_FILE_NAME 32

typedef struct {
  uint32_t disk_size;
  uint32_t block_count;
  uint32_t free_blocks;

} DiskHeader;


typedef struct {
  char f_name[MAX_FILE_NAME];
  uint32_t f_size;
  uint32_t f_start_block;
  uint32_t f_block_count;
  bool f_is_used;

} FileInfo;


typedef struct {
    DiskHeader header;
    FileInfo catalog[MAX_FILES];
} VirtualDiskSystem;

typedef struct {
    VirtualDiskSystem *fs;
    char disk_name[64];
} DiskHandler;


#define DATA_OFFSET(block_nr)  (sizeof(VirtualDiskSystem) + (block_nr * BLOCK_SIZE))
#define BLOCK_COUNT ((DISK_SIZE - sizeof(VirtualDiskSystem)) / BLOCK_SIZE)


