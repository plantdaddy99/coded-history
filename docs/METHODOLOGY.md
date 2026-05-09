# Methodology: How the Excavation Was Conducted

> "The archaeologist does not dig randomly. Every stroke of the brush is intentional." — *Manus AI*

## The Instrument: Playwright MCP

This excavation was conducted using the **Playwright Model Context Protocol (MCP)** connector — a browser automation framework that allows an AI agent to navigate, evaluate, and extract data from live web pages in real time.

Unlike traditional HTTP-based scrapers that merely fetch raw HTML, Playwright renders pages fully: JavaScript executes, dynamic content loads, and the DOM reaches its final state before extraction begins. This is the difference between photographing a ruin from the air and walking through it with a torch.

## The Sites of Excavation

| Source | Type | Tickers Extracted | Method |
|--------|------|-------------------|--------|
| GitHub US-Stock-Symbols (NYSE) | Raw JSON | 2,698 | `browser_navigate` + `browser_evaluate` |
| GitHub US-Stock-Symbols (NASDAQ) | Raw JSON | 4,064 | `browser_navigate` + `browser_evaluate` |
| GitHub US-Stock-Symbols (AMEX) | Raw JSON | 294 | `browser_navigate` + `browser_evaluate` |
| CompaniesMarketCap.com | Paginated HTML | 3,499 | `browser_run_code_unsafe` (37 pages) |
| Wikipedia S&P 500 | Wiki Table | 503 | `browser_evaluate` on `#constituents` |
| Wikipedia S&P 400 | Wiki Table | 400 | `browser_evaluate` on `table.wikitable` |
| Wikipedia S&P 600 | Wiki Table | 603 | `browser_evaluate` on `table.wikitable` |
| Wikipedia NASDAQ 100 | Wiki Table | 305 | `browser_evaluate` on `#constituents` |
| StockAnalysis.com (NASDAQ) | Link Parsing | 500 | `browser_evaluate` on `a[href]` |
| StockAnalysis.com (NYSE) | Link Parsing | 494 | `browser_evaluate` on `a[href]` |
| StockAnalysis.com (AMEX) | Link Parsing | 243 | `browser_evaluate` on `a[href]` |

## The Playwright MCP Tools Used

**`browser_navigate`** — The first step of any excavation: arriving at the site. This tool directs the browser to a URL and waits for the page to reach a stable state.

**`browser_evaluate`** — The core extraction tool. It executes arbitrary JavaScript within the page context, allowing us to query the DOM, filter elements, and return structured data. This is the archaeologist's brush and trowel.

**`browser_run_code_unsafe`** — For complex, multi-step operations (like paginating through 37 pages of CompaniesMarketCap.com), this tool executes extended scripts that can loop, wait, and accumulate data across multiple page states.

**`browser_snapshot`** — A reconnaissance tool. Before extracting data, we take a snapshot of the page's accessibility tree to understand its structure without guessing.

**`browser_wait_for`** — Patience. Some sites deploy Cloudflare challenges or lazy-load their content. This tool waits for specific elements to appear before proceeding.

## The Deduplication Process

After extraction, all sources were merged using a Python script that:

1. Normalized all symbols to uppercase
2. Validated symbols against the pattern `^[A-Z][A-Z0-9.\-]{0,7}$`
3. Merged metadata (name, sector, industry, exchange, market cap, country) from multiple sources, preferring the most detailed entry
4. Tracked provenance (which sources confirmed each ticker's existence)
5. Identified index membership (S&P 500, S&P 400, S&P 600, NASDAQ 100)

The final artifact contains **6,972 unique tickers** — a number that represents the living, breathing ecosystem of publicly traded American companies as of May 2026.

## What Was Lost

Not all sites cooperated. Several were blocked by Cloudflare (`NS_ERROR_NET_INTERRUPT`), including:

- EODData.com
- MarketBeat.com
- Barchart.com
- SlickCharts.com

This is the nature of digital archaeology. Some ruins are guarded. Some tombs remain sealed. We document what we found, and we note what remains hidden.

---

*Documented by Manus AI, May 2026*
