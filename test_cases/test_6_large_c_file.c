#include <stdio.h>
#include <stdint.h>
#include <stdbool.h>


#define PERIPHERAL_1_BASE_ADDR (0x40000000 + (1 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral1_TypeDef;

#define PERIPHERAL_1 ((Peripheral1_TypeDef*) PERIPHERAL_1_BASE_ADDR)

void peripheral_1_init(uint32_t baud_rate) {
    PERIPHERAL_1->CONTROL_REG &= ~0x01;
    PERIPHERAL_1->DATA_REG = baud_rate;
    PERIPHERAL_1->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_1->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_2_BASE_ADDR (0x40000000 + (2 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral2_TypeDef;

#define PERIPHERAL_2 ((Peripheral2_TypeDef*) PERIPHERAL_2_BASE_ADDR)

void peripheral_2_init(uint32_t baud_rate) {
    PERIPHERAL_2->CONTROL_REG &= ~0x01;
    PERIPHERAL_2->DATA_REG = baud_rate;
    PERIPHERAL_2->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_2->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_3_BASE_ADDR (0x40000000 + (3 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral3_TypeDef;

#define PERIPHERAL_3 ((Peripheral3_TypeDef*) PERIPHERAL_3_BASE_ADDR)

void peripheral_3_init(uint32_t baud_rate) {
    PERIPHERAL_3->CONTROL_REG &= ~0x01;
    PERIPHERAL_3->DATA_REG = baud_rate;
    PERIPHERAL_3->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_3->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_4_BASE_ADDR (0x40000000 + (4 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral4_TypeDef;

#define PERIPHERAL_4 ((Peripheral4_TypeDef*) PERIPHERAL_4_BASE_ADDR)

void peripheral_4_init(uint32_t baud_rate) {
    PERIPHERAL_4->CONTROL_REG &= ~0x01;
    PERIPHERAL_4->DATA_REG = baud_rate;
    PERIPHERAL_4->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_4->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_5_BASE_ADDR (0x40000000 + (5 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral5_TypeDef;

#define PERIPHERAL_5 ((Peripheral5_TypeDef*) PERIPHERAL_5_BASE_ADDR)

void peripheral_5_init(uint32_t baud_rate) {
    PERIPHERAL_5->CONTROL_REG &= ~0x01;
    PERIPHERAL_5->DATA_REG = baud_rate;
    PERIPHERAL_5->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_5->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_6_BASE_ADDR (0x40000000 + (6 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral6_TypeDef;

#define PERIPHERAL_6 ((Peripheral6_TypeDef*) PERIPHERAL_6_BASE_ADDR)

void peripheral_6_init(uint32_t baud_rate) {
    PERIPHERAL_6->CONTROL_REG &= ~0x01;
    PERIPHERAL_6->DATA_REG = baud_rate;
    PERIPHERAL_6->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_6->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_7_BASE_ADDR (0x40000000 + (7 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral7_TypeDef;

#define PERIPHERAL_7 ((Peripheral7_TypeDef*) PERIPHERAL_7_BASE_ADDR)

void peripheral_7_init(uint32_t baud_rate) {
    PERIPHERAL_7->CONTROL_REG &= ~0x01;
    PERIPHERAL_7->DATA_REG = baud_rate;
    PERIPHERAL_7->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_7->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_8_BASE_ADDR (0x40000000 + (8 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral8_TypeDef;

#define PERIPHERAL_8 ((Peripheral8_TypeDef*) PERIPHERAL_8_BASE_ADDR)

void peripheral_8_init(uint32_t baud_rate) {
    PERIPHERAL_8->CONTROL_REG &= ~0x01;
    PERIPHERAL_8->DATA_REG = baud_rate;
    PERIPHERAL_8->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_8->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_9_BASE_ADDR (0x40000000 + (9 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral9_TypeDef;

#define PERIPHERAL_9 ((Peripheral9_TypeDef*) PERIPHERAL_9_BASE_ADDR)

void peripheral_9_init(uint32_t baud_rate) {
    PERIPHERAL_9->CONTROL_REG &= ~0x01;
    PERIPHERAL_9->DATA_REG = baud_rate;
    PERIPHERAL_9->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_9->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_10_BASE_ADDR (0x40000000 + (10 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral10_TypeDef;

#define PERIPHERAL_10 ((Peripheral10_TypeDef*) PERIPHERAL_10_BASE_ADDR)

void peripheral_10_init(uint32_t baud_rate) {
    PERIPHERAL_10->CONTROL_REG &= ~0x01;
    PERIPHERAL_10->DATA_REG = baud_rate;
    PERIPHERAL_10->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_10->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_11_BASE_ADDR (0x40000000 + (11 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral11_TypeDef;

#define PERIPHERAL_11 ((Peripheral11_TypeDef*) PERIPHERAL_11_BASE_ADDR)

void peripheral_11_init(uint32_t baud_rate) {
    PERIPHERAL_11->CONTROL_REG &= ~0x01;
    PERIPHERAL_11->DATA_REG = baud_rate;
    PERIPHERAL_11->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_11->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_12_BASE_ADDR (0x40000000 + (12 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral12_TypeDef;

#define PERIPHERAL_12 ((Peripheral12_TypeDef*) PERIPHERAL_12_BASE_ADDR)

void peripheral_12_init(uint32_t baud_rate) {
    PERIPHERAL_12->CONTROL_REG &= ~0x01;
    PERIPHERAL_12->DATA_REG = baud_rate;
    PERIPHERAL_12->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_12->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_13_BASE_ADDR (0x40000000 + (13 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral13_TypeDef;

#define PERIPHERAL_13 ((Peripheral13_TypeDef*) PERIPHERAL_13_BASE_ADDR)

void peripheral_13_init(uint32_t baud_rate) {
    PERIPHERAL_13->CONTROL_REG &= ~0x01;
    PERIPHERAL_13->DATA_REG = baud_rate;
    PERIPHERAL_13->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_13->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_14_BASE_ADDR (0x40000000 + (14 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral14_TypeDef;

#define PERIPHERAL_14 ((Peripheral14_TypeDef*) PERIPHERAL_14_BASE_ADDR)

void peripheral_14_init(uint32_t baud_rate) {
    PERIPHERAL_14->CONTROL_REG &= ~0x01;
    PERIPHERAL_14->DATA_REG = baud_rate;
    PERIPHERAL_14->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_14->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_15_BASE_ADDR (0x40000000 + (15 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral15_TypeDef;

#define PERIPHERAL_15 ((Peripheral15_TypeDef*) PERIPHERAL_15_BASE_ADDR)

void peripheral_15_init(uint32_t baud_rate) {
    PERIPHERAL_15->CONTROL_REG &= ~0x01;
    PERIPHERAL_15->DATA_REG = baud_rate;
    PERIPHERAL_15->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_15->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_16_BASE_ADDR (0x40000000 + (16 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral16_TypeDef;

#define PERIPHERAL_16 ((Peripheral16_TypeDef*) PERIPHERAL_16_BASE_ADDR)

void peripheral_16_init(uint32_t baud_rate) {
    PERIPHERAL_16->CONTROL_REG &= ~0x01;
    PERIPHERAL_16->DATA_REG = baud_rate;
    PERIPHERAL_16->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_16->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_17_BASE_ADDR (0x40000000 + (17 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral17_TypeDef;

#define PERIPHERAL_17 ((Peripheral17_TypeDef*) PERIPHERAL_17_BASE_ADDR)

void peripheral_17_init(uint32_t baud_rate) {
    PERIPHERAL_17->CONTROL_REG &= ~0x01;
    PERIPHERAL_17->DATA_REG = baud_rate;
    PERIPHERAL_17->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_17->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_18_BASE_ADDR (0x40000000 + (18 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral18_TypeDef;

#define PERIPHERAL_18 ((Peripheral18_TypeDef*) PERIPHERAL_18_BASE_ADDR)

void peripheral_18_init(uint32_t baud_rate) {
    PERIPHERAL_18->CONTROL_REG &= ~0x01;
    PERIPHERAL_18->DATA_REG = baud_rate;
    PERIPHERAL_18->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_18->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_19_BASE_ADDR (0x40000000 + (19 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral19_TypeDef;

#define PERIPHERAL_19 ((Peripheral19_TypeDef*) PERIPHERAL_19_BASE_ADDR)

void peripheral_19_init(uint32_t baud_rate) {
    PERIPHERAL_19->CONTROL_REG &= ~0x01;
    PERIPHERAL_19->DATA_REG = baud_rate;
    PERIPHERAL_19->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_19->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_20_BASE_ADDR (0x40000000 + (20 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral20_TypeDef;

#define PERIPHERAL_20 ((Peripheral20_TypeDef*) PERIPHERAL_20_BASE_ADDR)

void peripheral_20_init(uint32_t baud_rate) {
    PERIPHERAL_20->CONTROL_REG &= ~0x01;
    PERIPHERAL_20->DATA_REG = baud_rate;
    PERIPHERAL_20->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_20->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_21_BASE_ADDR (0x40000000 + (21 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral21_TypeDef;

#define PERIPHERAL_21 ((Peripheral21_TypeDef*) PERIPHERAL_21_BASE_ADDR)

void peripheral_21_init(uint32_t baud_rate) {
    PERIPHERAL_21->CONTROL_REG &= ~0x01;
    PERIPHERAL_21->DATA_REG = baud_rate;
    PERIPHERAL_21->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_21->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_22_BASE_ADDR (0x40000000 + (22 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral22_TypeDef;

#define PERIPHERAL_22 ((Peripheral22_TypeDef*) PERIPHERAL_22_BASE_ADDR)

void peripheral_22_init(uint32_t baud_rate) {
    PERIPHERAL_22->CONTROL_REG &= ~0x01;
    PERIPHERAL_22->DATA_REG = baud_rate;
    PERIPHERAL_22->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_22->CONTROL_REG |= 0x01;
}

#define PERIPHERAL_23_BASE_ADDR (0x40000000 + (23 * 0x1000))

typedef struct {
    volatile uint32_t CONTROL_REG;
    volatile uint32_t STATUS_REG;
    volatile uint32_t DATA_REG;
    volatile uint32_t INTERRUPT_MASK;
} Peripheral23_TypeDef;

#define PERIPHERAL_23 ((Peripheral23_TypeDef*) PERIPHERAL_23_BASE_ADDR)

void peripheral_23_init(uint32_t baud_rate) {
    PERIPHERAL_23->CONTROL_REG &= ~0x01;
    PERIPHERAL_23->DATA_REG = baud_rate;
    PERIPHERAL_23->INTERRUPT_MASK = 0xFFFFFFFF;
    PERIPHERAL_23->CONTROL_REG |= 0x01;
}

struct NetworkConfig {
    int id;
    char hostname[50];
    uint32_t ip_address;
};

void setup_network_interface() {
    struct NetworkConfig conf;
    conf.id = 1;
    conf.ip_address = 0xC0A80101;
    
    // ERROR: Trying to assign a string with '=' instead of strcpy
    conf.hostname = "enterprise-router-01"; 
    
    printf("Configured %d\n", conf.id);
}

int main() {
    setup_network_interface();
    return 0;
}
