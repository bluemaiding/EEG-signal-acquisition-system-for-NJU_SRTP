#include "protocol.h"
#include <string.h>

/* Stage-A telemetry link state. TEST DATA ONLY until a real AFE source is
 * connected and EEG_STATUS_TEST_DATA is cleared by the data-source layer. */
static eeg_link_stats_t g_link = {0};

static void put_u16le(uint8_t *p, uint16_t v) { p[0]=(uint8_t)v; p[1]=(uint8_t)(v>>8); }
static void put_u32le(uint8_t *p, uint32_t v) { put_u16le(p,(uint16_t)v); put_u16le(p+2,(uint16_t)(v>>16)); }

uint16_t eeg_crc16(const uint8_t *data, uint32_t len)
{
    uint16_t crc = 0xFFFFu;
    while (len--) {
        crc ^= (uint16_t)*data++;
        for (unsigned k = 0; k < 8u; ++k) {
            crc = (uint16_t)((crc >> 1) ^ (0xA001u & (uint16_t)(-(int32_t)(crc & 1u))));
        }
    }
    return crc;
}

int eeg_pack_frame(uint8_t *out, uint16_t out_size,
                   const eeg_sample_block_t *block, uint16_t *frame_len)
{
    if (out == 0 || block == 0 || frame_len == 0) return -1;
    if (block->channels == 0u || block->channels > EEG_CHANNELS_MAX) return -2;
    if (block->samples == 0u) return -3;

    const uint16_t data_len = (uint16_t)(block->samples * block->channels * EEG_SAMPLE_BYTES);
    const uint16_t payload_len = (uint16_t)(EEG_FIXED_HEADER_LEN + data_len);
    const uint16_t total = (uint16_t)(4u + 2u + payload_len + 2u + EEG_FRAME_TAIL_LEN);
    if (out_size < total) return -4;

    uint8_t *p = out;
    *p++ = EEG_MAGIC0;
    *p++ = EEG_MAGIC1;
    *p++ = EEG_PROTO_VERSION;
    put_u16le(p, payload_len); p += 2;
    uint8_t *crc_start = p - 2;          /* len field included in CRC */
    put_u32le(p, block->seq);       p += 4;
    put_u32le(p, block->ms);        p += 4;
    put_u16le(p, block->samples);   p += 2;
    *p++ = block->channels;
    *p++ = block->fs_code;
    put_u16le(p, block->status);    p += 2;

    for (uint16_t s = 0; s < block->samples; ++s) {
        for (uint8_t c = 0; c < block->channels; ++c) {
            put_u32le(p, (uint32_t)block->ch[c]); p += 4;
        }
    }

    const uint32_t crc_len = (uint32_t)(2u + payload_len); /* len + seq..data */
    put_u16le(p, eeg_crc16(crc_start, crc_len)); p += 2;
    *p++ = 0x0Du;
    *p++ = 0x0Au;

    *frame_len = total;
    return 0;
}

void eeg_link_stats_get(eeg_link_stats_t *stats)
{
    if (stats) { stats->tx_frames=g_link.tx_frames; stats->tx_bytes=g_link.tx_bytes;
                 stats->overrun=g_link.overrun; stats->running=g_link.running; }
}

void eeg_link_stats_set_running(uint8_t running)
{
    g_link.running = running ? 1u : 0u;
}

void eeg_link_stats_add_tx(uint32_t frames, uint32_t bytes)
{
    g_link.tx_frames += frames;
    g_link.tx_bytes  += bytes;
}

void eeg_link_stats_add_overrun(void)
{
    g_link.overrun++;
}