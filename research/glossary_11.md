**Scale-up domain** — the set of accelerators joined by a memory-semantic fabric (NVLink, ICI, UALoE, NeuronLink or UALink) inside a server or rack, in which accelerators address each other's memory by load and store; its size sets which parallelism fits inside it (Chapter 11).
**Scale-out network** — the network of network interface cards and switches (InfiniBand or Ethernet) that joins scale-up domains into a cluster; carries data and pipeline parallelism and the collectives between domains (Chapter 11).
**Fabric** — the interconnect as a whole, both tiers and their topology, as the buyer receives it (Chapter 11).
**Collective** — an operation in which a group of accelerators exchanges and combines data together: all-reduce, reduce-scatter, all-gather and all-to-all are the four of this book (Chapter 11).
**All-reduce** — a collective after which every rank holds the elementwise sum of all ranks' vectors; a ring all-reduce is a reduce-scatter followed by an all-gather and is bandwidth-optimal (Chapter 11).
**All-to-all** — a collective in which every rank sends a distinct block to every other rank; the pattern of expert-parallel token dispatch in mixture-of-experts models (Chapter 11).
**Algorithm bandwidth and bus bandwidth** — algbw is the buffer size divided by the time of a collective; busbw is algbw multiplied by a correction factor (2(n-1)/n for all-reduce, (n-1)/n for reduce-scatter, all-gather and all-to-all) so that it can be compared with hardware peak independently of the rank count (Chapter 11).
**Alpha-beta model** — the cost model in which sending n bytes takes a start-up latency alpha plus n times a per-byte transfer time beta; it ignores contention and congestion (Chapter 11).
**Bisection bandwidth** — the bandwidth across the cut that divides a network into two equal halves; the measure of whether a topology can carry traffic between all pairs at once (Chapter 11).
**Oversubscription** — the ratio of downlink capacity to uplink capacity at a switch tier; a ratio above 1:1 means traffic between tiers can exceed the uplinks (Chapter 11).
**ECMP (equal-cost multi-path)** — routing that spreads flows over equal-cost paths by hashing header fields; with few large flows it balances poorly, which is the central scale-out problem reported by Meta and Alibaba (Chapter 11).
**Fat tree** — a topology of layers of switches in which a k-port design built from commodity switches supports k^3/4 hosts at full bisection bandwidth (Chapter 11).
**Rail-optimised topology** — a fat-tree variant in which each GPU's NIC attaches to a switch dedicated to that GPU's position in its node (Chapter 11).
**Dragonfly** — a topology in which groups of high-radix routers act as one virtual router, so a minimally routed packet crosses at most one global channel (Chapter 11).
**Optical circuit switch (OCS)** — a switch that reconfigures optical paths between blocks of chips, used with a 3D torus to route around failures and to tune the topology per job (Chapter 11).
**Co-packaged optics (CPO)** — optical engines integrated in the switch package instead of pluggable modules; vendor claims of power and resilience gains are not independently measured (Chapter 11).
**Linear pluggable optics (LPO)** — pluggable optical modules without the digital signal processing function (Chapter 11).
