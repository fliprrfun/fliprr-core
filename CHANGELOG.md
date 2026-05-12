# Changelog

All notable changes to the Fliprr Core project will be documented in this file.

## [Unreleased]
### Added
- Initial setup for the `taste_engine.py` background worker.
- C4 container architecture documentation.
- Basic GitHub Actions CI workflow for linting and testing Python utility scripts.
- Schema definitions for user taste profiles and swipe history.

### Changed
- Reconfigured the API boundary to route swaps directly through Jupiter aggregator rather than manual Raydium instructions.

### Security
- Added enforced slippage protection limits on all automated Super-flips to prevent sandwich attacks.
