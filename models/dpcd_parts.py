"""Compatibility wrapper for older imports.

New code should import from `models.blocks`, `models.attention`, or `models.visualization`.
"""

from .attention import (
    CBAM,
    DPFA,
    ECA,
    GAMAttention,
    GAM_Attention,
    ChannelExchange,
    Changer_channel_exchange,
    LocalGlobalAttention,
    TimeAttention2,
    eca_kernel_size as kernel_size,
)
from .blocks import (
    CGSU,
    CGSUDown,
    CGSU_DOWN,
    ConvBNReLU,
    Conv_BN_ReLU,
    DecoderBlock,
    Decoder_Block,
    EncoderBlock,
    Encoder_Block,
    channel_split,
)
from .visualization import log_feature

__all__ = [
    "CBAM",
    "DPFA",
    "ECA",
    "GAMAttention",
    "GAM_Attention",
    "ChannelExchange",
    "Changer_channel_exchange",
    "LocalGlobalAttention",
    "TimeAttention2",
    "kernel_size",
    "CGSU",
    "CGSUDown",
    "CGSU_DOWN",
    "ConvBNReLU",
    "Conv_BN_ReLU",
    "DecoderBlock",
    "Decoder_Block",
    "EncoderBlock",
    "Encoder_Block",
    "channel_split",
    "log_feature",
]
