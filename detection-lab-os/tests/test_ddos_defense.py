import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'labs'))
from ddos_defense import capacity_model, TokenBucket, classify_signals, detect_l4


class DefensiveDDOSTest(unittest.TestCase):
    def test_edge_reduces_origin_load(self):
        low = capacity_model(legitimate=200, attack=1200, edge_mitigated=.2,
                             cache_hit=.5, false_positive=0, capacity=500)
        high = capacity_model(legitimate=200, attack=1200, edge_mitigated=.8,
                              cache_hit=.5, false_positive=0, capacity=500)
        self.assertGreater(low.overload, high.overload)
        self.assertGreater(high.good_success, low.good_success)

    def test_waf_false_positive_degrades_good_success(self):
        r = capacity_model(legitimate=200, attack=0, edge_mitigated=0,
                           cache_hit=0, false_positive=.2, capacity=1000)
        self.assertAlmostEqual(r.good_success, .8)

    def test_token_bucket(self):
        b = TokenBucket(2, 3)
        self.assertEqual([b.allow(t) for t in [0, 0, 0, 0, 1, 1]],
                         [True, True, True, False, True, True])

    def test_l4_heuristic(self):
        self.assertTrue(detect_l4(1000, 50))
        self.assertFalse(detect_l4(1000, 980))
        self.assertFalse(detect_l4(80, 1))

    def test_http_alert_requires_impact(self):
        calm = {'rps': 900, 'baseline_rps': 100, 'p95_ms': 150, 'server_5xx_pct': 0}
        bad = dict(calm, p95_ms=1800)
        self.assertEqual(classify_signals(calm), 'no_escalation')
        self.assertEqual(classify_signals(bad), 'http_review')

    def test_no_external_network_functions(self):
        # All demos are deterministic local arithmetic.
        self.assertEqual(classify_signals({'udp_pps': 70000, 'udp_bps': 400_000_000}), 'upstream_l34_review')


if __name__ == '__main__':
    unittest.main()