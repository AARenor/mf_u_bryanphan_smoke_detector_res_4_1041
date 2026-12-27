# Smoke detector dinner review

[![make.fun · u-bryanphan-smoke-detector-restaurant-review-39152b5f](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)
[![rank](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/AARenor/mf_u_bryanphan_smoke_detector_res_4_1041/rank.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-smoke-detector-restaurant-review-39152b5f/AARenor/mf_u_bryanphan_smoke_detector_res_4_1041/reward.svg)](https://make.fun/bounty/u-bryanphan-smoke-detector-restaurant-review-39152b5f)

## Run

From the repository root, run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Alternatively, with `MAKEFUN_OUTPUT_DIR` unset:

```sh
OUTPUT_DIR=out python3 main.py
```

The program creates the requested directory when necessary and writes `entry.txt` there, so this command produces `out/entry.txt`. `MAKEFUN_OUTPUT_DIR` takes precedence; when it is unset, `OUTPUT_DIR` can select the directory, and the default is `/output`.

The file contains the single review line encoded as UTF-8. It has no trailing newline or other added bytes. The character count is printed to standard error. For this entry, the printed character count and the file size are both 94.

## License

MIT; see `LICENSE`.
