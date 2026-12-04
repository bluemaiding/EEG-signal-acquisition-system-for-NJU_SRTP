#include "transport.h"
#include "usart.h"

/* Stage-A: blocking send is acceptable at 115200 with one small frame every
 * ~80 ms. Replace with HAL_UART_Transmit_DMA + ring buffer for stage B. */
int transport_send(const uint8_t *buf, uint16_t len)
{
    HAL_StatusTypeDef st = HAL_UART_Transmit(&huart1, (uint8_t *)buf, len, 500u);
    return (st == HAL_OK) ? 0 : -1;
}