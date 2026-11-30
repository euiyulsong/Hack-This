"""Safe, offline DDoS defense learning examples. Never creates network traffic.

Usage:
    python labs/ddos_defense.py all
    python labs/ddos_defense.py capacity
    python labs/ddos_defense.py token
    python labs/ddos_defense.py classify
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Iterable
import argparse


@dataclass
class OriginResult:
    offered: float
    admitted: float
    good_served: float
    good_success: float
    overload: float


def capacity_model(*, legitimate: float, attack: float, edge_mitigated: float,
                   cache_hit: float, false_positive: float, capacity: float) -> OriginResult:
    """Simplified L7 demand model; not suitable for L3/4 SYN/UDP capacity planning."""
    assert legitimate >= 0 and attack >= 0 and capacity > 0
    assert all(0 <= x <= 1 for x in (edge_mitigated, cache_hit, false_positive))
    good_at_edge = legitimate * (1 - false_positive)
    cached_good = good_at_edge * cache_hit
    origin_good = good_at_edge - cached_good
    origin_attack = attack * (1 - edge_mitigated)
    offered = origin_good + origin_attack
    admitted = min(offered, capacity)
    completion_ratio = admitted / offered if offered else 1.0
    good_served = cached_good + origin_good * completion_ratio
    return OriginResult(offered, admitted, good_served,
                        good_served / legitimate if legitimate else 1.0,
                        max(0.0, offered - capacity))


@dataclass
class TokenBucket:
    rate: float
    burst: float
    tokens: float | None = None
    last: float = 0.0

    def __post_init__(self):
        if self.rate <= 0 or self.burst <= 0:
            raise ValueError('rate and burst must be positive')
        if self.tokens is None:
            self.tokens = self.burst

    def allow(self, now: float) -> bool:
        if now < self.last:
            raise ValueError('event time must be monotonic per identity')
        self.tokens = min(self.burst, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens < 1:
            return False
        self.tokens -= 1
        return True


def detect_l4(syn: int, established: int, minimum_syn: int = 100,
              completion_limit: float = 0.3) -> bool:
    """Synthetic aggregate heuristic. Must not be treated as a maliciousness verdict."""
    return syn >= minimum_syn and established / max(syn, 1) < completion_limit


def classify_signals(event: dict) -> str:
    """Route to investigation bucket, not block decision."""
    if event.get('udp_pps', 0) > 50000 and event.get('udp_bps', 0) > 200_000_000:
        return 'upstream_l34_review'
    if detect_l4(event.get('syn', 0), event.get('established', 0)):
        return 'syn_review'
    if (event.get('rps', 0) > event.get('baseline_rps', 1) * 4 and
        (event.get('p95_ms', 0) > 1500 or event.get('server_5xx_pct', 0) > 5)):
        return 'http_review'
    return 'no_escalation'


def run_capacity():
    print('L7 origin capacity example (RPS, synthetic)')
    for mitigation in (0.20, 0.85):
        r = capacity_model(legitimate=400, attack=1800, edge_mitigated=mitigation,
                           cache_hit=0.5, false_positive=0.02, capacity=600)
        print(f'  edge mitigation {mitigation:.0%}: origin={r.offered:.0f}, '
              f'overload={r.overload:.0f}, good success={r.good_success:.1%}')


def run_token():
    print('Rate-limit one identity: 2 tokens/s, burst 3 (no network)')
    b = TokenBucket(rate=2, burst=3)
    for t in (0, 0, 0, 0, 1, 1):
        print(f'  t={t:>2}: {"allow" if b.allow(t) else "429 / deny"}')


def run_classify():
    print('Synthetic telemetry classifications (all require investigation)')
    examples = [
        dict(name='healthy', baseline_rps=100, rps=110, p95_ms=100),
        dict(name='syn-candidate', syn=1400, established=100),
        dict(name='udp-candidate', udp_pps=70000, udp_bps=400_000_000),
        dict(name='http-candidate', baseline_rps=100, rps=900, p95_ms=2100),
        dict(name='normal-crowd', baseline_rps=100, rps=900, p95_ms=140, server_5xx_pct=0),
    ]
    for x in examples:
        print(f'  {x["name"]}: {classify_signals(x)}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('demo', choices=['all', 'capacity', 'token', 'classify'], nargs='?', default='all')
    args = parser.parse_args()
    for name, fn in (('capacity', run_capacity), ('token', run_token), ('classify', run_classify)):
        if args.demo in ('all', name):
            fn()


if __name__ == '__main__':
    main()