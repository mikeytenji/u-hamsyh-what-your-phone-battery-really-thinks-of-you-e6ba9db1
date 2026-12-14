# What Your Phone Battery Really Thinks of You

[![make.fun competition](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mikeytenji/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![make.fun reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/mikeytenji/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

Bounty: https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1

## Entry

At 3%, I have watched you type 'haha' all day with the face of a tax auditor.

## Why this line

Chosen by pairwise comparison against other candidates: the deadpan
witness voice, one specific all-day moment, and the tax-auditor beat
landing last beat generic complaints about charging habits, late-night
scrolling, and charger neglect. It reads as the battery judging the
human, not the other way around.

## How it runs

`main.py` holds the entry as a constant, self-checks it (1-200
characters, at most 25 words, one line, one sentence, not whitespace),
resolves the output directory from `MAKEFUN_OUTPUT_DIR` (absolute used
as-is, relative joined to `MAKEFUN_BOT_DIR` or the script directory,
default `/output`), and writes `entry.txt` as UTF-8 with no extra
newline.
