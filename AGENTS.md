# Compiler: rules for every AI agent

For any AI assistant or agent that reads or changes this repository, whatever its maker. The project's full notes are in [CLAUDE.md](CLAUDE.md) (what the project is, where things are, the working rules), its current state in [research/STATE.md](research/STATE.md) and its reasoning in [chain/README.md](chain/README.md): read all three before answering anything about the phone, a game or a fix. They apply to every agent, not only to Claude.

## Start every task at the chain, the pool and the web, in that order

Before analysing a run, proposing a fix or building anything:

1. ask the chain what it already holds on the topic (`python3 kit/f7.py chain find WORDS`, then `show` or `trace`), its conclusions and open items included: a planned first choice must not be skipped for its fallback;
2. read [research/pool/DIGEST.md](research/pool/DIGEST.md) for the projects involved, and when `state.json`'s last run is older than a day, or the topic is moving, read the project's newest commits at its source as well (the pool missed GameNative #2609 by hours on 11 Dec);
3. search the web for what the chain and the pool do not answer, label what comes back ([report], [doc], the device it was seen on) and never state a search summary as a page you read.

When other sessions work on the project at the same time (`coord/sessions.json`), read their board first: `python3 kit/f7.py coord show --fetch`; keep your own `coord/<session>.json` current, and start each message to another session with the JSON line `coord msg` gives ([coord/README.md](coord/README.md)).

Afterwards put what was learned back: new facts into `chain-inbox/` (or the link), and a source that helped and is not in the pool into `research/pool/registry/`. Say in the answer which of the three each main point came from.

## The rules that are never optional

- The repository is public: no game binaries, assets, dumps, keys, firmware, caches, generated code or GPU driver blobs, and no personal details (account names, serials, signer hashes, dump paths, time zones) in any commit.
- A figure not from the Fold 7's own logs names the device it came from.
- When a fact changes, `research/STATE.md` and the chain change in the same commit.
- Push only to the branch the session was given; open a pull request only when the owner asks.
