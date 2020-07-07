## Misc

- [x] Patch eko to include beta_1 and revert APFEL
- [x] update regression test
- [x] Make ObservableName class for properly storing "F2light" like objects
- [ ] in `Runner.__init__`: collect `default_args` in dictionaries (e.g. one for `eko` stuffs, interpolator-alpha_s-..., one for DIS theory parameters, pto-xiF-xiR-...)
- [ ] more metadata in benchmarks' logs


## Project management

- [ ] update wiki with test description and other useful things for develoment
- [ ] restrict Codecov coverage comparison on "feature/*" or "release/*" branches only (otherways it will always fail simply because *benchmarks* workflow it's not running on the other branches)

## Benchmark Suite

- [ ] add options to benchmark (with a local plugin `conftest.py`) to [silence warnings](https://docs.pytest.org/en/latest/warnings.html#pytest-mark-filterwarnings) from `quad`
  - so if we are not interested in the full warning report we can just focus on the new ones and silence the known ones
  - put a hard-coded list where to register warnings to be silenced
- [ ] add chance to rerun only failing benchmarks (see [docs](https://docs.pytest.org/en/latest/cache.html)) (only for local use)
- [ ] make a scratch area: uniquely identified by an increasing id
  - id are printed once stuffs are inserted in the table, user responsibility to manage ids

## Advertisement

- [ ] interesting high dimensional plots: https://plotly.com/python/scientific-charts/ (maybe for db or other kinds of visualization test-related)

## Done
- [x] 7/9 points ScaleVariations in the benchmark
- [x] Finish FONLL-A implementation and benchmark with our current APFEL