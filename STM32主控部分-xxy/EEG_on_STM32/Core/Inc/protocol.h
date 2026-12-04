#ifndef EEG_PROTOCOL_H
#define EEG_PROTOCOL_H

#include "main.h"
#include <stdint.h>

/* EEG_on_STM32 stage-A telemetry protocol (TEST DATA ONLY, not real EEG).
 * All multi-byte fields are little-endian.
 *
 * Frame:
 * AA 55 | ver u8 | len u16 | seq u32 | ms u32 | samples u16 |
 * channels u8 | fs_code u8 | status u16 | data[len-14] | crc16 u16 | 0D 0A
 *
 * len counts bytes from seq through the end of data (14 header/status bytes
 * + samples*channels*4). CRC16 is CRC-16/MODBUS over bytes from len through
 * the end of data (includes len itself, excludes magic, CRC and tail).
 */

#define EEG_MAGIC0                 0xAAu
#define EEG_MAGIC1                 0x55u
#define EEG_PROTO_VERSION          1u
#define EEG_CHANNELS_MAX           8u
#define EEG_SAMPLES_PER_FRAME      20u
#define EEG_FIXED_HEADER_LEN       14u   /* seq..status, counted by len */
#define EEG_FRAME_TAIL_LEN         2u
#define EEG_SAMPLE_BYTES           4     /* int32_t, stage-A temp format */

#define EEG_STATUS_TEST_DATA       0x0001u
#define EEG_STATUS_OVERRUN         0x0002u

/* fs_code values */
#define EEG_FS_CODE_250            0u
#define EEG_FS_CODE_1000           1u

typedef struct {
    uint32_t seq;
    uint32_t ms;
    uint16_t samples;
    uint8_t  channels;
    uint8_t  fs_code;
    uint16_t status;
    int32_t  ch[EEG_CHANNELS_MAX];
} eeg_sample_block_t;

typedef struct {
    uint32_t tx_frames;
    uint32_t tx_bytes;
    uint32_t overrun;
    uint8_t  running;
} eeg_link_stats_t;

uint16_t eeg_crc16(const uint8_t *data, uint32_t len);
int eeg_pack_frame(uint8_t *out, uint16_t out_size,
                   const eeg_sample_block_t *block, uint16_t *frame_len);
void eeg_link_stats_get(eeg_link_stats_t *stats);
void eeg_link_stats_set_running(uint8_t running);
void eeg_link_stats_add_tx(uint32_t frames, uint32_t bytes);
void eeg_link_stats_add_overrun(void);

#endif /* EEG_PROTOCOL_H */