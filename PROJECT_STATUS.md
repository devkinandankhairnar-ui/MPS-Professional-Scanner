# MPS Professional Growth Stock Decision Engine

---

## Project Vision

Build a Professional Growth Stock Decision Engine based on:

- Mark Minervini
- William O'Neil (CANSLIM)
- Qullamaggie

Goal:

Identify only the highest probability growth stocks using
Daily + Weekly + Market + Pattern analysis.

---

## Current Version

Version : v5.0

Status : Stable

Last Backup :

MPS_v5_WeeklyScanner_Complete

---

# Completed Modules

## Data Engine

✅ Daily Downloader

✅ Nifty Universe

✅ Raw Database

---

## Daily Engine

✅ Daily Indicators

✅ Trend Template

✅ RS Ranking

✅ ADR

✅ ATR

✅ Pivot

✅ Volume Ratio

---

## Scanner Engine

✅ Scanner Filters

✅ Scanner Scoring

✅ Scanner Grading

✅ Entry Signal

✅ Recommendation Engine

✅ Trade Planner

---

## Weekly Engine

✅ Weekly Database

✅ Weekly Indicators

✅ Weekly Scoring

✅ Weekly Stage

✅ Weekly Scanner

✅ Weekly Scanner Report

---

# Current Folder Structure

config/

analysis/

scanner/

weekly/

reports/

data/

run_scanner.py

run_weekly.py

run_weekly_scanner.py

---

# Current Workflow

Download Data

↓

Daily Indicators

↓

Weekly Database

↓

Weekly Indicators

↓

Weekly Score

↓

Weekly Stage

↓

Weekly Scanner

↓

Daily Scanner

↓

Trade Planner

---

# Next Module

Daily + Weekly Merge Engine

Purpose:

Merge Daily Scanner

+

Weekly Scanner

↓

Generate High Confidence Stocks

---

# Future Roadmap

Phase 1

☐ Daily + Weekly Merge

☐ Confidence Score

☐ Final Scanner

---

Phase 2

☐ FTD Engine

☐ Distribution Days

☐ Market Pulse

---

Phase 3

☐ VCP Detection

☐ Pivot Quality

☐ Base Detection

☐ Tightness Detection

---

Phase 4

☐ AI Decision Engine

☐ Institutional Score

☐ Professional Excel Report

---

# Final Scanner Goal

Columns

Ticker

Daily Status

Weekly Status

Stage

Confidence

Recommendation

Buy Above

Stop Loss

Target 1

Target 2

Remarks

---

# Version History

v1

Project Started

v2

Trend Template

v3

Professional Scanner

v4

Trade Planner

v5

Weekly Engine Complete

---

# Notes

Do not modify Stable Modules unless necessary.

Always:

1. Build

2. Test

3. Verify

4. Backup

Then continue.
## Phase 8 - Market Module

✅ Market Data Download completed
✅ Market Correction Engine completed
✅ market_correction.csv generated successfully

Next Module:
➡ Rally Attempt Engine