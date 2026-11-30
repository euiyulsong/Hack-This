# Detection Lab — Network → Detection Engineering

한국어 기반의 네트워크 보안 / Detection Engineering 학습 및 실습 사이트입니다.

## What you can do

### v2 심화 학습 (2026-11-25)

- **13개 모듈에 Deep Dive 추가**: 정확한 관측 필드, 원시 로그·상관분석, Python 최소 실행 코드, 예상 출력, 흔한 오탐, 실전 확인 과제, 공식 문서
- **14개 Python 코드 레시피**: CIDR, TCP state, DNS entropy, Zeek 정규화, scan, beacon, brute force, exfil, event-time window, dedup, join, precision/recall, stable alert key, Agent 승인 게이트
- **8개 보안 조사 플레이북**: 네트워크 스캐닝, C2, DNS tunneling, brute force, lateral movement, exfiltration, K8s egress, Agentic triage
- **실시간 스트림 이벤트 시뮬레이터**: 60초 tumbling window, 0/10/30/60초 허용 지연, 중복 처리 ON/OFF, threshold 변경, 각 이벤트의 ACCEPT/LATE/DEDUP 판정과 집계 결과 확인
- Browser JS 코딩 실습은 실제 브라우저 Worker에서 실행. Python은 외부 네트워크에 접근하지 않는 CLI로 실행


- 13개 커리큘럼: TCP/IP, CIDR/NAT, DNS, HTTP/TLS, Cloud/K8s, Zeek/EDR, ATT&CK, Sigma, Kafka Windowing, Agentic Investigation
- 브라우저 네트워크 실습 4종: TCP handshake, CIDR calculator, DNS analysis, TLS visibility
- `279`개의 **합성** unified security telemetry log 검색, CSV/JSON 다운로드
- 6개 탐지 룰: Port Scan, C2 Beacon, DNS anomaly, Exfiltration, Brute Force, Lateral Movement
- 브라우저에서 Threshold 튜닝 → TP/FP/FN/TN, Precision/Recall/F1 확인
- JS Worker에서 직접 탐지 코드 편집·실행 (2초 타임아웃), 12문항 퀴즈
- Python 3 표준 라이브러리만 사용하는 동등한 탐지 예제 및 unittest

**Safety**: 모든 IP는 사설망 또는 문서화용 예약 주소이며 실제 네트워크 스캔, 공격, 서버 차단을 수행하지 않습니다. 계정이나 로그를 수집·전송하지 않습니다. 학습 데이터의 `scenario`, `malicious` 필드는 오직 평가용입니다. Worker에는 이 레이블을 제공하지 않습니다.

## Quickstart: Website

```bash
cd detection-engineering-lab
python -m http.server 8000
# open http://localhost:8000
```

`index.html`을 직접 열 수도 있지만 브라우저별 Web Worker/file 정책 때문에 HTTP 서버 실행을 권장합니다.

## Quickstart: Python

```bash
python labs/recipes.py all
python labs/recipes.py scan
python labs/detector.py --rule all
python labs/detector.py --rule scan --threshold 18 --show-ids
python labs/detector.py --rule beacon --threshold 0.16
python -m unittest discover -s tests -v
```

## Static Deployment

No build step, no Node dependency. Render Static Site 설정:
- Build command: `echo ready`
- Publish directory: `.`
- Start command: not required

GitHub Pages / Cloudflare Pages에서도 별도 빌드 없이 배포할 수 있습니다. 사이트는 서버 API를 호출하지 않고 브라우저에서만 동작합니다.

## Data and limitations

`synthetic-events.json` is an intentionally simplified, synthetic **unified** event schema (conn, dns, auth and process context in one record), **not** a faithful Zeek conn.log, dns.log, VPC Flow or Sysmon raw log. Do not use it to validate real-world detection performance. Evaluation is event-level on the known synthetic labels; production rules require validation against actual sensor schemas, threat emulation, environmental baselines, alert/incident-level adjudication, and access controls.

## Official documentation

- https://docs.zeek.org/en/current/reference/logs/index.html
- https://docs.suricata.io/en/latest/output/eve/eve-json-output.html
- https://attack.mitre.org/
- https://sigmahq.io/docs/basics/rules.html
- https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html
- https://kubernetes.io/docs/concepts/services-networking/network-policies/

## Practical learning track

1. **Network**: TCP, UDP, CIDR/NAT, DNS, HTTP/TLS, firewall; read one field-level log.
2. **Telemetry**: normalize Zeek/Suricata/VPC/EDR safely, preserve missing values and provenance.
3. **Detection**: model one ATT&CK hypothesis, group by host × event time, tune FP/FN.
4. **Streaming**: replay out-of-order events; compare watermarks and duplicate behavior.
5. **Investigation**: prove or reject hypotheses using original evidence, not LLM inference alone.

### Verification

```bash
python labs/recipes.py all
python -m unittest discover -s tests -v
node --check app.js
node --check content.js
node --check deep-content.js
```

### Source-of-truth caveat

The interactive stream demo is a deterministic single-process teaching model, not a Flink or Kafka runtime or a guarantee of exactly-once. The generated Python snippets use a toy but explicit synthetic schema. Do not treat built-in `malicious`/`scenario` labels or event-level precision as real-world detection quality.

## Operating Systems track — OS for Detection Engineering (v3)

This release adds 11 Korean OS lessons and 8 **browser-only models** to connect Linux internals to host-based threat detection. The OS simulator deliberately does **not** execute host kernel syscalls or touch the user computer. The real Python demos below are safe to run locally with standard library only.

### OS essentials

1. Kernel/user mode and syscall boundaries; context switch != syscall.
2. Process lifecycle (fork/exec/wait/exit, PID reuse and process lineage).
3. CPU scheduler, runnable/blocked, thread vs coroutine, `await`.
4. Virtual memory, page fault, RSS, COW and OOM.
5. File descriptors, open-file descriptions, `dup`, socket, `epoll`.
6. IPC, signals, subprocess and graceful shutdown.
7. UID, GID, `chmod`, `umask`, Linux capabilities.
8. Inodes, hard/symbolic links, `/proc`, logs, `rename` durability.
9. Race conditions, locks, semaphores and idempotency.
10. Host telemetry: `auditd`, eBPF, EDR and process-to-network correlation.
11. Namespaces, cgroups, K8s process identity, OOMKilled/throttling.

### Browser OS lab

Use menu **OS 인터랙티브 실습** or `/#oslab` to modify: syscall steps; `fork→exec→exit→wait`; educational round-robin timeline; shared-vs-independent FD offsets; virtual address/page mapping; Unix rwx checks; race/mutex/semaphore; process exec→connect event joins; and quick quiz.

These are clearly labelled **educational models**, not implementations of Linux's default scheduler, full Unix permission checking, or real syscalls.

### Execute Python OS demos (locally)

```bash
python labs/os_essentials.py all
python labs/os_essentials.py process
python labs/os_essentials.py fd
python labs/os_essentials.py permissions
python labs/os_essentials.py correlation
python -m unittest discover -s tests -v
```

Linux `/proc`, cgroup files and `strace` references require Linux and appropriate permissions. Scripts only inspect their own processes, run their own child processes, and modify temporary files; they do not access external networks or elevate privileges.

Official references are in the site's Resources menu: Linux man-pages, docs.kernel.org, Python documentation, and MITRE ATT&CK Process Creation.

## DDoS 예방 및 탐지 실습 (v4)

웹사이트 `#ddoslab` 메뉴에서 안전한 합성 모델로 아래 내용을 연습할 수 있습니다.

- L3 볼류메트릭, L4 SYN flood / UDP reflection, L7 HTTP flood, cache bypass 구분
- Edge/CDN/WAF/Origin 보호 위치와 한계
- Origin 용량, Edge 완화율, 캐시 HIT, 정상 사용자 오탐 차단 조절
- Token Bucket `rate/burst`, IP vs 사용자 ID, NAT 정상 사용자 공유 문제
- 429 vs 503, bounded admission, retry storm, incident triage, rollback
- Python CLI: `python labs/ddos_defense.py all`
- 전체 테스트: `python -m unittest discover -s tests -v`

**안전**: 어떠한 DDoS/패킷 발생 기능도 없습니다. 브라우저는 외부 공격 트래픽을 전송하지 않고 로컬 배열과 산술 계산만 사용합니다. Edge 완화율 등은 학습용 가정이며 벤더 제품의 실제 보호 성능을 의미하지 않습니다.

공식 문서:
- AWS DDoS mitigation: https://docs.aws.amazon.com/whitepapers/latest/aws-best-practices-ddos-resiliency/mitigation-techniques.html
- Cloudflare proactive defense: https://developers.cloudflare.com/ddos-protection/best-practices/proactive-defense/
- NGINX request limiting: https://nginx.org/en/docs/http/ngx_http_limit_req_module.html

## Python 코드 초압축 가이드 (v5)

왼쪽 네트워크/OS/DDoS 모듈 31개와 Workspace 주요 탭, 시뮬레이터 내부 탭을 포함해 총 63개의 Python 3 표준 라이브러리 예제를 제공합니다. 예제는 코드 복사 후 `python3 example.py`로 로컬에서 실행합니다. 브라우저의 시뮬레이터는 JavaScript이며, Python 코드를 실제로 실행하지 않습니다. 각 코드에는 예상 결과와 오탐/보안 주의사항이 표시됩니다. 모든 Python 63개 코드 스니펫은 문법·기본 실행 검증을 통과했습니다.

### 63개 Python 핵심 예제 CLI

```bash
python labs/python_quick_examples.py --list
python labs/python_quick_examples.py oslab:fd
python labs/python_quick_examples.py detection:beacon
python labs/python_quick_examples.py --show ddoslab:tokens
```

모든 예제는 합성/로컬 정보만 다루며 공격 트래픽을 발생시키지 않습니다.