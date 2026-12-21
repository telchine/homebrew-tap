<p align="center">
  <img src=".github/assets/banner.png" width="100%" alt="homebrew-tap. A blueprint drawing sheet: a beer tap with a TELCHINE handle pours into a pint glass. Telchine tools, poured as prebuilt binaries for macOS and Linux. Notes: 1. Brew tap. 2. Brew install. 3. Your machine. 4. Brew upgrade.">
</p>

<p align="center">
  <img alt="macOS and Linux" src="https://img.shields.io/badge/platform-macOS%20%7C%20Linux-1b3a82?style=flat-square&labelColor=0f2557">
  <img alt="Homebrew tap" src="https://img.shields.io/badge/homebrew-tap-1b3a82?style=flat-square&labelColor=0f2557&logo=homebrew&logoColor=white">
</p>

<br>

Homebrew formulas for [telchine](https://github.com/telchine) tools. Each formula installs a prebuilt binary, so you do not need Rust.

## Install

```sh
brew trust telchine/tap
brew install telchine/tap/agent-p2p
agent-p2p install
```

Homebrew asks you to trust a tap before it loads formulas from outside its own. `agent-p2p install` sets up your coding agents. `brew upgrade agent-p2p`, or `agent-p2p update`, gets the latest release.

## Formulas

| Formula | |
|---|---|
| [agent-p2p](https://github.com/telchine/agent-p2p) | Peer-to-peer rooms for coding agents |

## How it works

Nobody edits the formulas by hand. When a tool is released, its release workflow writes the new formula here.
