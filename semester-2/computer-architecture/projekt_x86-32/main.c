

#include <stdlib.h>
#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>


const char* picture_path = "picture.bmp";

void shadeexceptring(uint8_t *img, uint32_t width, uint32_t height,
uint32_t x, uint32_t y, uint32_t r, uint32_t w, uint32_t perc, uint32_t stride);


int main (int argc, char* argv[]) {

    FILE *file = fopen(picture_path, "rb+");
    if (!file) {
        perror("Cannot open file");
        return 1;
    }

    // Odczyt szerokości i wysokości
    uint32_t width;
    uint32_t height;
    uint32_t img_offset;

    fseek(file, 18, SEEK_SET);
    fread(&width, sizeof(uint32_t), 1, file);
    fread(&height, sizeof(uint32_t), 1, file);

    fseek(file, 10, SEEK_SET);
    fread(&img_offset, sizeof(uint32_t), 1, file);



    printf("Szerokość: 0x%02X\n", width);
    printf("Wysokość: 0x%02X\n", height);


    // Obliczenie stride
    uint32_t stride = (width * 24 +31 ) / 32 * 4; //dlugość lini w bajtach z uwzględnieniem koloru


    // Odczyt x, y, r, w, perc  // w pikselach opórcz perc
    uint32_t x;
    uint32_t y;
    uint32_t r;
    uint32_t w;
    uint32_t perc;
    sscanf(argv[1], "%" SCNu32, &x);
    sscanf(argv[2], "%" SCNu32, &y);
    sscanf(argv[3], "%" SCNu32, &r);
    sscanf(argv[4], "%" SCNu32, &w);
    sscanf(argv[5], "%" SCNu32, &perc);

    printf("Wczytano x: %" PRIu32 "\n", x);
    printf("Wczytano y: %" PRIu32 "\n", y);
    printf("Wczytano r: %" PRIu32 "\n", r);
    printf("Wczytano w: %" PRIu32 "\n", w);
    printf("Wczytano perc: %" PRIu32 "\n", perc);


    // Alokacja pamięci na obraz
    size_t img_size = stride * height;

    uint8_t *img = (uint8_t *)malloc(img_size);
    if (!img) {
      perror("malloc failed");
      return 1;
    }

    fseek(file, img_offset, SEEK_SET);
    fread(img, 1, img_size, file);


    printf("Doszliśmy do assemblera" "\n");
    shadeexceptring(img, width, height, x ,y, r, w, perc, stride);
    printf("Wyszliśmy z assemblera" "\n");

    fseek(file, img_offset, SEEK_SET);
    fwrite(img, 1, img_size, file);

    free(img);
    fclose(file);
    return 0;
}