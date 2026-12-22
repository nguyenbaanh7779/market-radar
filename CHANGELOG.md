# Changelog

All notable changes to this project are documented in this file. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Run the daily job on a Mac with launchd, since Arena refuses GitHub's runners ([#3](https://github.com/nguyenbaanh7779/market-radar/pull/3), [`cef688c`](https://github.com/nguyenbaanh7779/market-radar/pull/3/commits/cef688c3392319eca7ad5ecd5bbc0de9d4ac2bda))
- Add progress reports for the supervisor in `docs/report/` (Vietnamese briefs, one per date), starting with 19/11/2026 ([#5](https://github.com/nguyenbaanh7779/market-radar/pull/5), [`a6998ba`](https://github.com/nguyenbaanh7779/market-radar/pull/5/commits/a6998ba471dc61542f87492cd9e369531a30290a))
- Add the data-understanding notebook `01_data_understanding` with figures in `docs/figures/` ([#6](https://github.com/nguyenbaanh7779/market-radar/pull/6), [`7552050`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/7552050ae4f6db061c604e289b78fd01ed7a5220))
- Report highs and lows beyond the ceiling or floor of the day in `market-radar check` ([#6](https://github.com/nguyenbaanh7779/market-radar/pull/6), [`531635c`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/531635cde28068c2a954e7ceab4be4105b32919e))
- Add the 26/11/2026 progress report on data understanding ([#6](https://github.com/nguyenbaanh7779/market-radar/pull/6), [`18dd7c3`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/18dd7c3c5ffccef8d4636020f2a086d806107c11))
- Add product research and an MVP product timeline in `docs/product/`, with the 04/12, 10/12 and 24/12 reports ([#7](https://github.com/nguyenbaanh7779/market-radar/pull/7))
  - Add the product brief, market and competitor analysis, process with gates and interview guide ([`f86332a`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/f86332aa431a8ed81d16494908e96d5b5e3fb87f), [`3dc6797`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/3dc679702b92c5758325e308ac50c75092f9e721), [`2809f1f`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/2809f1fe93989dca58e5dc3ba4cd864bf8dd89ad))
  - Rebuild the product around one ledger format and one ruler, with experiments A and B ([`766e143`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/766e143cd6367975e0bc2ce4a9cf879d1e579d8e), [`d690ee8`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/d690ee855ee66defdf0d4084826955c952927723))
  - Add the 04/12 and 10/12 progress reports, correct the 10/12 experiment thresholds and outline the 24/12 report ([`24f541b`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/24f541bdc03dba7f9c34409bc6ea0778c82088a4), [`d690ee8`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/d690ee855ee66defdf0d4084826955c952927723), [`ce17580`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/ce1758083c1874bd795c0e0b1470e2b464b2e862), [`74c25dd`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/74c25dd763e66c5855de769f9525581b8e6efb91))
  - Describe the website (public scorecard, Google sign-in) with flow, system and screen figures ([`48feb5e`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/48feb5edccc953f2d3756d85f528af7c793aaeab))
  - Add research directions on news and Vietnamese stocks in `docs/research/` ([`3342c60`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/3342c608cf4e4162e4a922ee85154fb24e42f960))
  - Set one MVP product timeline around the broker scorecard, with news as the research extension; B, simulated orders and sign-in parked ([`6b27a53`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/6b27a53b20ab6e412d1ff1eb67faf825b9b2023e), [`0f9caea`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/0f9caea2038db5ef766653463492ca53e7d81fe3))
- Add the 24/12 report with forecasting as the thesis core and the scorecard as the product core ([#8](https://github.com/nguyenbaanh7779/market-radar/pull/8))
  - Put news first and ask whether public information forecasts excess return over VN-Index better than prices alone ([`9b565f9`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/9b565f9f484452d44e849818104900bd43da8754), [`5a99611`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/5a9961100ced9e4d99c0660bc7278fe17b87ca09), [`b6d07eb`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/b6d07eb8aaa7fc21dc7a8d9845a6643cecde6b95))
  - Refresh the market scan: new Vietnamese studies, the HNX→HOSE transfer, the FTSE upgrade, SSC rules ([`5a99611`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/5a9961100ced9e4d99c0660bc7278fe17b87ca09))
  - Reschedule the timeline to about 24 hours a week: gate on 11/01/2027, launch on 22/02 ([`b73ee14`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/b73ee14d0f8897b7a0a9ceba0e90a97f2d2f44c9), [`b1f1de3`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/b1f1de3c58567ddb51e6ebbc98d9df5fc5459035))
  - Check Vietstock and HOSE disclosures as news sources for times, archive depth and terms ([`65cca1b`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/65cca1b14a83cbbeef355f0b4fc01d7c00c99ee6))
  - Add literature notes and an LLM cost estimate in `docs/research/` ([`b04776f`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/b04776f1dd563220168e6a8a7a80a41874aceee6), [`a62df89`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/a62df8972280f4818db36301aed71996cee4d9de))
  - Add `CLAUDE.md` with the Markdown convention of one line per paragraph ([`b29b7a4`](https://github.com/nguyenbaanh7779/market-radar/pull/8/commits/b29b7a40cb59e66924fdc1b510dcfeabc0111b1b))

### Changed

- Write the newsletter in plain language: a summary, words first with the real numbers in brackets, confidence words and reasons per stock ([#4](https://github.com/nguyenbaanh7779/market-radar/pull/4), [`2c71314`](https://github.com/nguyenbaanh7779/market-radar/pull/4/commits/2c71314173110406d7b86c03da184f98e489e1e7))
- Apply price limits by the exchange of the day (`exchange_history`, 14 transfers) and void labels across copied bars ([#6](https://github.com/nguyenbaanh7779/market-radar/pull/6), [`2f5a7d5`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/2f5a7d5927989cebf524a2aced0ac3ad65319a36), [`531635c`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/531635cde28068c2a954e7ceab4be4105b32919e))
- Record the data decisions (θ stays 0.2%, sample stays 2023), the new baseline and the SSI data plan ([#6](https://github.com/nguyenbaanh7779/market-radar/pull/6), [`26c42d6`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/26c42d6dd4b52e87cccc516efec9a9a6f2bdd12e), [`baa0015`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/baa0015dac21ad3fedc936940a8038d6d36c0e78))
- Present market-radar as a product rather than a course project: research questions, proposal and supervisor steps leave the docs and reports, and the newsletter disclaimer now reads "Sản phẩm thử nghiệm" ("Experimental product") ([#7](https://github.com/nguyenbaanh7779/market-radar/pull/7), [`e19cccd`](https://github.com/nguyenbaanh7779/market-radar/pull/7/commits/e19cccd1d8c055bb550bb932b9c30db912120bf0))
- Move SHS, MBS, PVS and IDC from HNX to HOSE on 2026-12-28 with a per-transfer first-session limit of ±7 %; `model_version` suffixes change ([#9](https://github.com/nguyenbaanh7779/market-radar/pull/9), [`6a64016`](https://github.com/nguyenbaanh7779/market-radar/pull/9/commits/6a64016ad0959eed014bbf25b71f0b8dc1e09be0), [`7ff6981`](https://github.com/nguyenbaanh7779/market-radar/pull/9/commits/7ff698176d33d1d8b47113f4aeb72c3bc5128567), [`ffc44b2`](https://github.com/nguyenbaanh7779/market-radar/pull/9/commits/ffc44b2fbf00281bdbcda2f428cbe0b2f28169cd))

### Fixed

- Stop retrying when the data source refuses access (HTTP 401/403) and exit with code 4 ([#3](https://github.com/nguyenbaanh7779/market-radar/pull/3), [`94afc4a`](https://github.com/nguyenbaanh7779/market-radar/pull/3/commits/94afc4a906e4dae10a662bded97c0608ef0f7d6c))
- Correct the VN30 list from HOSE review results: BVH out, VPL in ([#6](https://github.com/nguyenbaanh7779/market-radar/pull/6), [`7e47177`](https://github.com/nguyenbaanh7779/market-radar/pull/6/commits/7e4717704ab1647dee1d016af9578b1b31b8cf7b))

## [0.1.0] - 2026-11-18

Walking skeleton: the three modules run end to end on real data, with CI and the daily job ([#1](https://github.com/nguyenbaanh7779/market-radar/pull/1))

### Added

- Add the package skeleton: `market-radar` CLI, settings and universe in `config/`, trading calendar ([`1110fbf`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/1110fbf9dfa80af0dc962c2d12bb927d6b407dbe), [`3604be8`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/3604be8590dc866e9b365559c4f29d5054e9d88a))
- Add the data layer: Arena bars (vnstock v6 optional), Parquet store, quality checks ([`61a0a59`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/61a0a59e11f8501d48142be5e3920e8eceb1b625))
- Add Module 1 signals: market state, sector rotation, ticker flags, portfolio status ([`37f3e66`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/37f3e669c01f6315826ecb1e449e562fb3f612f8))
- Add Module 2 forecaster: UP/DOWN/SIDEWAY labels, 4 models, purged walk-forward and DM test ([`92ae5c8`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/92ae5c84aba906e3da749eb752fab10da80fa35f), [`9544886`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/9544886f6151489c918804938a398613a4e2f0b2))
- Add Module 3 paper trading: lots, T+2, fees and tax, weekly rebalance; backtest vs VN30 ([`145bc90`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/145bc907c2de5779ec8bb3ee690ca8216fef68d9), [`b88219e`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/b88219ef9bf846f51823738a9d375d0ecb67245d))
- Add the daily pipeline: forward-test logs, paper account, Vietnamese Telegram newsletter ([`0fc51e4`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/0fc51e43ac14d535a07f4e3b9674eb22fc6d229d), [`5ed321d`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/5ed321d5506426b7980b15800d01c6393fce4da2))
- Add GitHub Actions: CI and the 05:30 ICT daily run committing state to the `data` branch ([`44465b9`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/44465b9c7ce124f1545142fdb3f64fa13788a104))
- Add docs: research design, architecture and data dictionary, setup guide, 13-week TODO ([`a309488`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/a309488aa42444892569ec04c36b192f25ef9a5f), [`6a96864`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/6a9686498a8f984d1b72d044b11c053fde6b0137), [`020affe`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/020affe4aba42802dda6797a2dad231febe56fc2), [`a626fee`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/a626feee9554ba42a4080fbf033ec9fc2aae7ee3), [`1c28ccf`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/1c28ccf0e3eca73e48ba60221f6db8151aa15678), [`02c0702`](https://github.com/nguyenbaanh7779/market-radar/pull/1/commits/02c0702f8f19422334bf6a2278239f62176af2ad))

[Unreleased]: https://github.com/nguyenbaanh7779/market-radar/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/nguyenbaanh7779/market-radar/releases/tag/v0.1.0
