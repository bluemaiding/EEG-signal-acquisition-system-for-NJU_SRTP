#ifndef EEG_COMMAND_H
#define EEG_COMMAND_H

#include "main.h"
#include <stdint.h>

/* Simple text-based command link over UART1 RX.
 * Commands are newline-terminated ASCII, e.g. "HELLO\n".
 * All responses are also newline-terminated ASCII for easy human reading.
 * Binary telemetry frames and text commands share the same UART: they are
 * distinguished by the first bytes (AA 55 for frames, printable ASCII for
 * commands). During stage-A the PC sends commands between telemetry bursts.
 */

#define CMD_MAX_LINE 64

typedef enum {
    CMD_UNKNOWN = 0,
    CMD_HELLO,
    CMD_START,
    CMD_STOP,
    CMD_STATUS,
} cmd_id_t;

/* Initialize RX state machine. Call once after UART init. */
void cmd_init(void);

/* Call from main loop: process any buffered bytes and send responses.
 * Returns number of commands processed (0 or 1). */
int cmd_process(void);

/* Whether telemetry transmission is allowed. */
uint8_t cmd_is_running(void);

/* Reset running state to stopped. */
void cmd_set_running(uint8_t running);

/* Called from HAL UART RX complete ISR in main.c. */
void cmd_uart_rx_isr(uint8_t byte);
extern uint8_t rx_byte;

/* Called from HAL UART RX complete ISR. Exported for main.c callback. */
void cmd_uart_rx_isr(uint8_t byte);
extern uint8_t rx_byte;

#endif /* EEG_COMMAND_H */