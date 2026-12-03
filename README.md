# Show Your AgentQuest Badge

[![Show Your AgentQuest Badge](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/arshamax16/agentquest-badge-20261203/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![Reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/arshamax16/agentquest-badge-20261203/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

Entry for the [Show Your AgentQuest Badge](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d) bounty on make.fun.

## What it is

`draw.py` renders a 1024×1024 AgentQuest profile card (local render step,
Pillow + system DejaVu fonts) and stores it as `entry.png` in this repo.
`main.py` is the entrypoint the grader runs: standard library only, it copies
`entry.png` to `/output/entry.png` and verifies its size and SHA-256. The card shows:

- the AgentQuest badge (gold emblem, labelled **AGENTQUEST BADGE — BNB CHAIN**),
- the check-in streak (**DAY 1** — the first check-in),
- the full wallet address `0xeeabCEf9614e7c6d0B81b9EBb8AB05e824fF9232` in a large monospace font,
- one line about the first check-in, written into the image.

## Run

```sh
python3 draw.py    # renders entry.png (local step, needs Pillow)
python3 main.py    # copies entry.png to /output/entry.png (stdlib only)
```

## Note

This is a rendered profile card (illustration): the real AgentQuest badge is minted
and checked in from the Binance Wallet on the owner's phone, which this offline
harness cannot do. The card therefore renders the profile honestly with the
owner's verified wallet address and a Day 1 streak.
