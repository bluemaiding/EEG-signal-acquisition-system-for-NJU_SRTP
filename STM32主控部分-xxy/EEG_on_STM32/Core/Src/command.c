#include "command.h"
#include "protocol.h"
#include "usart.h"
#include "transport.h"
#include <string.h>
#include <stdio.h>

/* RX ring buffer for incoming ASCII lines. */
static volatile uint8_t  rx_buf[CMD_MAX_LINE * 2];
static volatile uint16_t rx_head = 0;
static volatile uint16_t rx_tail = 0;

static uint8_t  g_running = 0;
uint8_t rx_byte;  /* HAL single-byte reception target */

static void cmd_put_byte(uint8_t b)
{
    uint16_t next = (uint16_t)((rx_head + 1u) % sizeof(rx_buf));
    if (next != rx_tail) {
        rx_buf[rx_head] = b;
        rx_head = next;
    }
    /* else: overflow -> drop byte; stage-A commands are tiny */
}

/* Called by HAL UART RX complete interrupt (byte-at-a-time). */
void cmd_uart_rx_isr(uint8_t byte)
{
    cmd_put_byte(byte);
}

void cmd_init(void)
{
    rx_head = rx_tail = 0;
    g_running = 0;
    /* Start first byte reception. */
    HAL_UART_Receive_IT(&huart1, &rx_byte, 1);
}

static void cmd_send_text(const char *s)
{
    transport_send((const uint8_t *)s, (uint16_t)strlen(s));
}

static int cmd_execute(const char *line)
{
    if (strcmp(line, "HELLO") == 0) {
        char buf[96];
        eeg_link_stats_t st;
        eeg_link_stats_get(&st);
        snprintf(buf, sizeof(buf),
                 "HELLO EEG_on_STM32 proto=1 running=%u tx_frames=%lu overrun=%lu\r\n",
                 st.running, (unsigned long)st.tx_frames, (unsigned long)st.overrun);
        cmd_send_text(buf);
        return 1;
    }
    if (strcmp(line, "START") == 0) {
        cmd_set_running(1);
        cmd_send_text("OK START\r\n");
        return 1;
    }
    if (strcmp(line, "STOP") == 0) {
        cmd_set_running(0);
        cmd_send_text("OK STOP\r\n");
        return 1;
    }
    if (strcmp(line, "STATUS") == 0) {
        char buf[128];
        eeg_link_stats_t st;
        eeg_link_stats_get(&st);
        snprintf(buf, sizeof(buf),
                 "STATUS running=%u tx_frames=%lu tx_bytes=%lu overrun=%lu\r\n",
                 st.running, (unsigned long)st.tx_frames,
                 (unsigned long)st.tx_bytes, (unsigned long)st.overrun);
        cmd_send_text(buf);
        return 1;
    }
    cmd_send_text("ERR UNKNOWN_CMD\r\n");
    return 0;
}

int cmd_process(void)
{
    static char line[CMD_MAX_LINE];
    static uint16_t line_len = 0;
    int processed = 0;

    while (rx_tail != rx_head)
    {
        uint8_t b = rx_buf[rx_tail];
        rx_tail = (uint16_t)((rx_tail + 1u) % sizeof(rx_buf));

        if (b == '\n' || b == '\r')
        {
            if (line_len > 0)
            {
                line[line_len] = '\0';
                cmd_execute(line);
                line_len = 0;
                processed = 1;
            }
            /* ignore extra \r after \n */
        }
        else if (line_len < CMD_MAX_LINE - 1)
        {
            line[line_len++] = (char)b;
        }
        else
        {
            line_len = 0;  /* line too long, discard */
            cmd_send_text("ERR LINE_TOO_LONG\r\n");
        }
    }
    return processed;
}

uint8_t cmd_is_running(void) { return g_running; }

void cmd_set_running(uint8_t running) { g_running = running ? 1u : 0u; }