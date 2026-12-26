# Folio Lens

A local Indian stock portfolio analyser with automatic daily-price refresh and an unsupervised machine-learning model. No paid AI key, brokerage login or third-party Python packages required.

## Try it on a Mac

1. Download the ZIP and double-click to extract it. Open **index.html** to explore the synthetic demo offline.
2. For market data, install [Python 3](https://www.python.org/downloads/macos/) (3.10 or newer). Open Terminal, type `cd ` with a trailing space, drag the extracted folder into Terminal and press Return.
3. Run `python3 server.py`. Your browser should open [Folio Lens](http://127.0.0.1:8765). If macOS reports a certificate error with a python.org installation, run Install Certificates.command in the Python folder under Applications.
4. Choose **Edit holdings** and **Analyse holdings** to try the prefilled example with market data. Replace those entries with your own or import a CSV matching [example.csv](example.csv). For BSE you can use codes like 500325.BO. Enter 1–25 unique symbols, whole shares and positive average costs. Omit currency signs and thousands separators.
5. Leave the tab and Terminal open for 15-minute refreshes. Browsers may pause background tabs. Reloading resets the demo. Press Control+C in Terminal to stop.

On Windows, run `py server.py` from the extracted directory.

## How to read it

- Market value uses the most recent daily bar shared by all holdings. Unrealised gain compares that value with quantity times average cost. One-session change compares the last two shared bars.
- The chart reconstructs today's quantities over earlier dates. It does not track purchases, sales, dividends, taxes or fees. Check for stale dates, splits and other corporate actions.
- The model compares the latest return and five-session root-mean-square return against earlier standardised observations. The score is the percentage of earlier points whose fifth-neighbour distance was smaller, excluding self matches. Requires 66 shared observations. A high score means an unusual combination of moves, including possible data errors. It estimates neither the probability of loss nor future returns. There is no trading integration.

## Data and privacy

The local Python server requests up to one year of daily bars from an unofficial Yahoo Finance chart endpoint. Prices can be delayed, incomplete or unavailable. A current daily bar may still change. Results are cached in memory for ten minutes. Consult the [provider terms](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html) before use. Use a licensed feed for production.

Only symbols are requested from the provider, which also receives standard connection metadata. Quantities and costs are processed in the browser. Keep private CSVs outside the repository. Never overwrite the tracked example with real holdings. This server is for local use only. GitHub Pages alone can display the demo but cannot run the Python service.

## Development

The interface and model are in index.html. The price adapter is in server.py. Run `node test.cjs` with Node.js 20+ for offline calculation and validation tests. Node is optional for app users.
