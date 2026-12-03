# Tooling reviews for Kava v0.29

The Ethermint tooling patch starts at the published `v0.21.0-kava-v29.0` tag. It reproduces the three-file packaging change in #90 that builds and verifies five targets in read-only CI. The release series reproduces the Go module published for the Kava v0.29 dependency update. [Ethermint #90](https://github.com/Kava-Labs/ethermint/pull/90) · [Release patches and verification](../kava-v0.29/)

From the registry root, run `python3 scripts/verify-release.py releases/kava-v0.29-review-tools` to replay the tooling patch and compare its tree to the fork.
