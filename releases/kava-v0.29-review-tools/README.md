# Tooling reviews for Kava v0.29

These additional patches start at the public fork commit targeted by each tooling PR. The release registry records the vanilla upstream tags and the trees consumed by the Kava dependency PR. [Release series](../kava-v0.29/)

| Fork | Review base | Changes |
| --- | --- | --- |
| Ethermint | Security PR #89 | The original full-lint cleanup commit reproduces the tree of the restacked PR when applied to the security head. [Lint #87](https://github.com/Kava-Labs/ethermint/pull/87) |

Run `python3 scripts/verify-release.py releases/kava-v0.29-review-tools` to compare the remaining tooling tree with its PR head. Fold accepted patches into the release series and update the downstream pins before tagging.
