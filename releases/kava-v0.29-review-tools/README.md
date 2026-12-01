# Tooling reviews for Kava v0.29

These additional patches start at the public fork commit targeted by each tooling PR. The release registry records the vanilla upstream tags and the trees consumed by the Kava dependency PR. [Release series](../kava-v0.29/)

| Fork | Review base | Changes |
| --- | --- | --- |
| CometBFT | Security PR #9 | Five commits carry forward the v0.37 lint rules on Go 1.27 and stabilize the mempool, light client and block sync fixtures. [Tooling #8](https://github.com/Kava-Labs/cometbft/pull/8) · [Security #9](https://github.com/Kava-Labs/cometbft/pull/9) |
| Cosmos SDK | Security PR #562 | The test network allows time for the first block and releases resources after failed validator startup. The simapp regression starts a second network after an occupied port. [Test harness #563](https://github.com/Kava-Labs/cosmos-sdk/pull/563) |
| Ethermint | Security PR #89 | The original full-lint cleanup commit reproduces the tree of the restacked PR when applied to the security head. [Lint #87](https://github.com/Kava-Labs/ethermint/pull/87) |

Run `python3 scripts/verify-release.py releases/kava-v0.29-review-tools` to compare all three trees with their PR heads. Fold accepted patches into the release series and update the downstream pins before tagging.
