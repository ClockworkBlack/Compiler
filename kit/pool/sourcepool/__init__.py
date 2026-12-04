"""The source pool: OpenCrawl reads every source the research relies on, and the results land in research/pool/.

    registry (research/pool/registry/*.yaml)      what to read, how far to trust it, what a change would mean
    + every URL the research cites (cited.py)     so nothing the reports depend on is left out
        -> OpenCrawl sources (collect.py)         OpenCrawl's polite fetcher, scheduler and SQLite store, with
                                                  plug-ins for code forges and vendor channels (forge.py, vendor.py,
                                                  links.py)
        -> research/pool/ (render.py)             a digest of what changed, one page per source, news, firmware,
                                                  link health, and the data as JSON

Run it with `python -m sourcepool run` from kit/pool (README.md there).
"""

__version__ = "1.0.0"
