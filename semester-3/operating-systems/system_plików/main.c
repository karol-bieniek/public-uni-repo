
#include "file_system.h"
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <stdio.h>
#include <stdbool.h>

int read_from_virtual_disk(DiskHandler *d_handler, char *file_name) {
    int start_block = -1;
    size_t size = 0;
    for (int i=0; i < MAX_FILES; i++) {
        if (strcmp(d_handler->fs->catalog[i].f_name, file_name) == 0 && d_handler->fs->catalog[i].f_is_used) {
            start_block = d_handler->fs->catalog[i].f_start_block;
            size = d_handler->fs->catalog[i].f_size;
        }
    }
    if (start_block == -1) {
        printf("Plik %s nie istnieje\n", file_name);
        return -1;
    }

    char *buffer = (char *)malloc(size);
    FILE *disk = fopen(d_handler->disk_name, "r");
    if (!disk) { fprintf(stderr, "Nie można otworzyć dysku\n"); free(buffer); return -1; }
    fseek(disk, DATA_OFFSET(start_block), SEEK_SET);
    fread(buffer, sizeof(char), size, disk);
    fclose(disk);

    printf("Zawartość pliku: %s\n%s", file_name, buffer);
    free(buffer);

    return 0;
}


void get_allocation_map(VirtualDiskSystem *fs, uint8_t *map_buffer) {
    memset(map_buffer, 0, BLOCK_COUNT * sizeof(uint8_t));
    for (int i = 0; i < MAX_FILES; i++) {
        if (fs->catalog[i].f_is_used) {

            uint32_t start = fs->catalog[i].f_start_block;
            uint32_t count = fs->catalog[i].f_block_count;

            if (start + count > BLOCK_COUNT) {
                fprintf(stderr, "Ostrzeżenie: Plik %s wychodzi poza zakres dysku!\n", fs->catalog[i].f_name);
                continue;
            }

            for (uint32_t j = 0; j < count; j++) {
                map_buffer[start + j] = 1;
            }
        }
    }
}

void get_owner_map(VirtualDiskSystem *fs, int *owner_map_buffer) {
    memset(owner_map_buffer, -1, BLOCK_COUNT * sizeof(int));
    for (int i = 0; i < MAX_FILES; i++) {
        if (fs->catalog[i].f_is_used) {

            uint32_t start = fs->catalog[i].f_start_block;
            uint32_t count = fs->catalog[i].f_block_count;

            if (start + count > BLOCK_COUNT) {
                continue;
            }

            for (uint32_t j = 0; j < count; j++) {
                owner_map_buffer[start + j] = i;
            }
        }
    }
}



int find_free_blocks(VirtualDiskSystem *fs, int blocks_needed) {
    uint8_t map[BLOCK_COUNT];
    get_allocation_map(fs, map);

    int free_counter = 0;
    int current_start = -1;

    for (int i = 0; i < BLOCK_COUNT; i++) {
        if (map[i] == 0) {
            if (free_counter == 0) {
                current_start = i;
            }
            free_counter++;

            if (free_counter == blocks_needed) {
                return current_start;
            }
        } else {
            free_counter = 0;
            current_start = -1;
        }
    }
    return -1;
}


int create_disk(const char *disk_name) {
    // UTWORZENIE DYSKU
    FILE *disk = fopen(disk_name, "wb");
    if (!disk) { fprintf(stderr, "Nie udało się utworzyć dysku"); return 1; }

    long written = 0;
    char buffer[BLOCK_SIZE];
    memset(buffer, 0, BLOCK_SIZE);

    while (written < DISK_SIZE) {
        size_t to_write = BLOCK_SIZE;

        if (DISK_SIZE - written < BLOCK_SIZE) {
            to_write = DISK_SIZE - written;
        }
        fwrite(buffer, 1, to_write, disk);
        written += to_write;
    }

    // ZAPIS PODSTAWOWYCH INFORMACJI -> PRZYGOTOWANIE DANYCH
    DiskHeader header;
    header.disk_size = DISK_SIZE;
    header.block_count = BLOCK_COUNT;
    header.free_blocks = BLOCK_COUNT;

    VirtualDiskSystem file_system;
    memset(&file_system, 0, sizeof(VirtualDiskSystem));
    file_system.header = header;


    // ZAPIS DANYCH
    rewind(disk);
    fwrite(&file_system, sizeof(VirtualDiskSystem), 1, disk);
    fclose(disk);

    return 0;
}




void show_files(VirtualDiskSystem *fs) {
    bool is_catalog_empty = true;
    for (int i=0; i < MAX_FILES; i++) {
        if (fs->catalog[i].f_is_used) {
            printf("%s\n", fs->catalog[i].f_name);
            is_catalog_empty = false;
        }
    }
    if (is_catalog_empty) {
        printf("Nie ma żadnych plików\n");
    }
}


int copy_into_virtual_disk(DiskHandler *disk_handler, char *file_name) {
    // czy nie ma już takiego pliku
    for (int i=0; i< MAX_FILES; i++) {
        if (strcmp(disk_handler->fs->catalog[i].f_name, file_name)==0  && disk_handler->fs->catalog[i].f_is_used) {
            fprintf(stderr, "Plik o nazwie '%s' już istnieje na dysku\n", file_name);
            return -1;
        }
    }

    // KOPIOWANIE PLIKU DO PAMIĘCI
    FILE* copied_file = fopen(file_name, "rb");
    if (!copied_file) { fprintf(stderr, "Nie można otworzyć pliku\n"); return -1; }

    fseek(copied_file, 0, SEEK_END);
    size_t size = ftell(copied_file);
    rewind(copied_file);

    uint8_t *buffer = (uint8_t *)malloc(size);
    if (!buffer) { perror("Brak pamięci"); fclose(copied_file); return -1; }

    if (fread(buffer, 1, size, copied_file) != size) {
        fprintf(stderr, "Błąd odczytu\n");
        free(buffer);
        fclose(copied_file);
        return -1;
    }
    fclose(copied_file);

    // ZAPIS Z PAMIĘCI NA DYSK WIRTUALNY

    // wolne miejsce w katalogu
    int free_slot = -1;
    for (int i=0; i<MAX_FILES; i++) {
        if (!disk_handler->fs->catalog[i].f_is_used) {
            free_slot = i;
            break;
        }
    }
    if (free_slot == -1) {
        fprintf(stderr, "Brak miejsca w katalogu");
        return -1;
    }

    // wolny blok
    int blocks_needed = 0;
    while (size > blocks_needed * BLOCK_SIZE) {
        blocks_needed++;
    }

    int start_block = find_free_blocks(disk_handler->fs, blocks_needed);
    if (start_block == -1) {
        fprintf(stderr, "Nie mam wolnego miejsca na dysku!\n");
        return -1;
    }
    disk_handler->fs->catalog[free_slot].f_start_block = start_block;
    disk_handler->fs->catalog[free_slot].f_block_count = blocks_needed;
    disk_handler->fs->catalog[free_slot].f_size = size;
    disk_handler->fs->catalog[free_slot].f_is_used = true;


    size_t name_size = sizeof(disk_handler->fs->catalog[free_slot].f_name);
    strncpy(disk_handler->fs->catalog[free_slot].f_name, file_name, name_size - 1);
    disk_handler->fs->catalog[free_slot].f_name[name_size - 1] = '\0';

    // printf("Zawartość pliku:\n%s\n", buffer);


    // ZAPIS NA DYSK
    FILE* disk = fopen(disk_handler->disk_name, "rb+");
    if (!disk) { fprintf(stderr, "Nie można otworzyć pliku\n"); free(buffer); return -1; }
    fseek(disk, DATA_OFFSET(start_block),SEEK_SET);
    fwrite(buffer, 1, size, disk);

    // AKTUALZACJE FS
    rewind(disk);
    fwrite(disk_handler->fs, sizeof(VirtualDiskSystem), 1, disk);

    fclose(disk);
    free(buffer);

    return 0;
}



int copy_to_real_disk(DiskHandler *d_handler, char *file_name, char *new_file_name) {
    size_t file_size = 0;
    int start_block = -1;
    for (int i=0; i<MAX_FILES; i++) {
        if (strcmp(d_handler->fs->catalog[i].f_name, file_name) == 0 && d_handler->fs->catalog[i].f_is_used) {
            file_size = d_handler->fs->catalog[i].f_size;
            start_block = d_handler->fs->catalog[i].f_start_block;
            break;
        }
    }
    if (start_block == -1) { fprintf(stderr, "Nie ma takiego pliku\n"); return -1; }

    char *buffer = (char *) malloc(file_size);

    FILE *disk = fopen(d_handler->disk_name, "rb");
    if (!disk) {
        fprintf(stderr, "Nie można otworzyć dysku!\n");
        free(buffer);
        return -1;
    }

    fseek(disk, DATA_OFFSET(start_block), SEEK_SET);
    fread(buffer, sizeof(char), file_size, disk);
    fclose(disk);

    FILE *new_file = fopen(new_file_name, "wb");
    if (!new_file) {
        fprintf(stderr, "Nie można utworzyć pliku docelowego!\n");
        free(buffer);
        return -1;
    }
    fwrite(buffer, sizeof(char), file_size, new_file);
    fclose(new_file);
    free(buffer);

    return 0;
}


int delete_file(DiskHandler *d_handler, char *deleted_file) {
    if (!deleted_file) {
        fprintf(stderr, "Nie podano nazwy pliku do usunięcia\n");
        return -1;
    }

    bool is_file_exist = false;
    for (int i=0; i<MAX_FILES; i++) {
        if (strcmp(d_handler->fs->catalog[i].f_name, deleted_file) == 0 && d_handler->fs->catalog[i].f_is_used) {
            d_handler->fs->catalog[i].f_is_used = false;
            is_file_exist = true;
            break;
        }
    }
    if (!is_file_exist) { fprintf(stderr, "Plik o nazwie '%s' nie istnieje\n", deleted_file); return -1; }

    FILE *disk = fopen(d_handler->disk_name, "rb+");
    rewind(disk);
    fwrite(d_handler->fs, sizeof(VirtualDiskSystem), 1, disk);
    fclose(disk);

    return 0;
}


void print_disk_info(VirtualDiskSystem *fs) {
    uint8_t allocation_map[BLOCK_COUNT];
    int owner_map[BLOCK_COUNT];

    get_allocation_map(fs, allocation_map);
    get_owner_map(fs, owner_map);

    printf("ADRES-----------TYP---------------------ROZMIAR--------STAN\n");
    printf("0               DiskHeader              %lu            zajęty\n", sizeof(DiskHeader));
    for (int i=0; i<MAX_FILES; i++) {
        unsigned long address = sizeof(DiskHeader) + i*sizeof(FileInfo);
        const char *stan = fs->catalog[i].f_is_used ? "zajety" : "wolny";
        printf("%lu             FileInfo                %lu            %s\n", address, sizeof(FileInfo), stan);
    }

    for (int i=0; i<BLOCK_COUNT; i++) {
        const char *stan = allocation_map[i]==1 ? "zajety" : "wolny";
        int owner_id = owner_map[i];
        unsigned long size = BLOCK_SIZE;
        if (owner_id != -1) {
            uint32_t fully_used_blocks = fs->catalog[owner_id].f_block_count-1;
            for (uint32_t j = 0; j < fully_used_blocks; j++) {
                size = 0;
                printf("%lu             DataBlock               %lu        %s\n", DATA_OFFSET(i+j), size, stan);
            }
            i += fully_used_blocks;
            size = BLOCK_SIZE - (fs->catalog[owner_id].f_size - BLOCK_SIZE * fully_used_blocks);
        }
        printf("%lu             DataBlock               %lu        %s\n", DATA_OFFSET(i), size, stan);



    }

}


int main(int argc, char *argv[]) {
    char DISK_NAME[] = "virtual_disk";
    if (argc > 1 && strcmp(argv[1], "-create") == 0) {
        if(create_disk(DISK_NAME)==0) printf("Pomyślnie utowrzono dysk: '%s'\n", DISK_NAME);
        return 0;
    }

    FILE *disk = fopen(DISK_NAME, "rb+");
    if (!disk) {
        printf("Dysk nie istnieje!\n");
        return 1;
    }

    VirtualDiskSystem file_system;
    fread(&file_system, sizeof(VirtualDiskSystem), 1, disk);
    fclose(disk);

    DiskHandler disk_handler;
    disk_handler.fs = &file_system;
    strcpy(disk_handler.disk_name, DISK_NAME);


    if (argc > 1 && strcmp(argv[1], "-del_disk") == 0) {
        if (remove(DISK_NAME) == 0) printf("Dysk '%s' został usunięty.\n", DISK_NAME);

    } else if (argc > 1 && strcmp(argv[1], "-show") == 0) {
        show_files(disk_handler.fs);

    }else if (argc > 2 && strcmp(argv[1], "-copy_in") == 0) {
        char *file_name = argv[2];
        if (copy_into_virtual_disk(&disk_handler, file_name)==0)
            printf("Pomyślnie utorzono plik: '%s'\n", file_name);

    } else if (argc > 2 && strcmp(argv[1], "-read") == 0) {
        char *file_name = argv[2];
        read_from_virtual_disk(&disk_handler, file_name);

    } else if (argc > 2 && strcmp(argv[1], "-copy_out") == 0) {
        char *file_name = argv[2];
        char copy_file[MAX_FILE_NAME + 10];
        snprintf(copy_file, sizeof(copy_file), "copy_%s", file_name);
        if (copy_to_real_disk(&disk_handler, file_name, copy_file)==0)
            printf("Pomyślnie skopiowany plik '%s' na zewnątrz dysku\n", file_name);

    } else if (argc > 2 && strcmp(argv[1], "-del_file") == 0) {
        char *file_name = argv[2];
        if (delete_file(&disk_handler, file_name)==0)
            printf("Pomyślnie usunięto plik '%s' z dysku\n", file_name);

    } else if (argc > 1 && strcmp(argv[1], "-info") == 0) {
        print_disk_info(disk_handler.fs);

    } else {
        printf("Nieprawidłowa komenda!\n");
    }
    return 0;
}

