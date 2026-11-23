"""CPU checks of packing and scalar loss attribution in the selected native trainer."""

import unittest
import torch
from native_hooks import block_causal_mask, attribute


class PackedCausalTests(unittest.TestCase):
    def test_packed_attention_matches_each_sequence(self):
        rng = torch.Generator().manual_seed(894)
        x = torch.randn(1, 2, 8, 8, generator=rng)
        seg = torch.tensor([[1, 1, 1, 2, 2, 2, 2, 0]])
        output = torch.nn.functional.scaled_dot_product_attention(
            x, x, x, attn_mask=block_causal_mask(seg)
        )
        for a, b in [(0, 3), (3, 7)]:
            part = x[:, :, a:b, :]
            solo = torch.nn.functional.scaled_dot_product_attention(
                part, part, part, is_causal=True
            )
            torch.testing.assert_close(output[:, :, a:b, :], solo, atol=1e-6, rtol=1e-6)

    def test_logged_addends_sum_to_loss(self):
        from open_instruct.rl_utils import masked_mean

        loss = torch.tensor([[0.3, -0.8, -0.5, 0.4, 0.6, 3.2, 0.0]])
        codes = torch.tensor([[1, 2, 3, 4, 5, 0, 0]])
        denom = 19
        true = masked_mean(loss, codes > 0, None, denom)
        logged = attribute(loss, codes, true, denom)
        torch.testing.assert_close(logged.sum(), true)


if __name__ == "__main__":
    unittest.main(verbosity=2)
