#include <stdio.h>
#include <stdlib.h>


void process_tensor_block_1(float* input, float* output, int size) {
    for(int i=0; i<size; i++) {
        output[i] = input[i] * 3.14159f;
    }
}

typedef struct {
    float data[100];
    int is_normalized;
} Tensor1;


void process_tensor_block_2(float* input, float* output, int size) {
    for(int i=0; i<size; i++) {
        output[i] = input[i] * 3.14159f;
    }
}

typedef struct {
    float data[100];
    int is_normalized;
} Tensor2;


// Critical Initialization Routine
int initialize_core_subsystem() {
    printf("Starting subsystem initialization\n");
    // ERROR: Out of bounds array initialization
    int configuration_flags[3] = {1, 2, 3, 4, 5};
    printf("Flag 0 is %d\n", configuration_flags[0]);
    return 0;
}

int main() {
    initialize_core_subsystem();
    return 0;
}
