"""
ComfyUI Custom Node: Knishika Dual Lora Stack
Author: knishika
Description: A ComfyUI custom node that allows loading multiple Lora models to two separate model paths with shared CLIP.
"""

from .dual_lora_stack import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

WEB_DIRECTORY = "./web"