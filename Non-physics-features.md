# Benchmarks

- [ ] fix & improve `navigator`
- [ ] upgrade benchmark for not rerunning APFEL each and every time with `sandbox`
- [ ] write benchmarks for CC

## timing
- [ ] integrate [`airspeed-velocity`](https://asv.readthedocs.io/en/stable/index.html)
  - example with [`numpy`](https://pv.github.io/numpy-bench/)
  - more involved example with [`astropy`](https://www.astropy.org/astropy-benchmarks/)
  - we need some pure running benchmarks (without APFEL, caching and everything) for the timing

# Docs

- [ ] include tutorials with [`nbsphinx`](https://nbsphinx.readthedocs.io/)

#### Move to `md`

A possible tool to make writing docs easier is [`myst-parser`](https://myst-parser.readthedocs.io/en/latest/),
since it is providing the same tools of `reST` simply by extending `md` syntax
(so it will be easier also for people new to python, or python-docs, to write
and manage the docs)
