#ifndef EEG_TRANSPORT_H
#define EEG_TRANSPORT_H

#include "main.h"
#include <stdint.h>

/* Stage-A blocking UART transport. Swap the implementation here later for
 * DMA UART or USB CDC without touching protocol/app code. */
int transport_send(const uint8_t *buf, uint16_t len);

#endif /* EEG_TRANSPORT_H */