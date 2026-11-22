"""Deterministic per-sample streams shared by rollout and evaluation entry points."""
import hashlib
import struct


def sample_seed(run_seed, step, prompt_slot, sample_index):
    fields = struct.pack('>QQQQ', run_seed, step, prompt_slot, sample_index)
    return int.from_bytes(hashlib.sha256(b'TastyRL/sample/v1\0' + fields).digest()[:8], 'big') >> 1
