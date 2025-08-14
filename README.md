# Stress Test

A Python-based tool to simulate realistic traffic patterns to a target endpoint, including normal loads, random spikes, and guaranteed periodic spikes. Designed for testing **auto-scaling**, **Lambda concurrency**, and overall system performance.

## Features

* Simulates multiple clients sending requests concurrently.
* Generates variable traffic:

  * Low/medium traffic during normal periods.
  * Random spikes to mimic sudden load bursts.
  * Guaranteed spike at least once every 2 hours.
* Adjustable number of requests per client and pause intervals.
* Asynchronous and highly performant using `aiohttp` and `asyncio`.
* Logs request status for monitoring and debugging.

## Requirements

* Python 3.8+
* `aiohttp` library

```bash
pip install aiohttp
```

## Configuration

Modify the following variables in `load_generator.py`:

| Variable           | Description                                                   |
| ------------------ | ------------------------------------------------------------- |
| `TARGET_URL`       | The URL you want to send requests to.                         |
| `AVERAGE_REQUESTS` | Average number of requests per interval.                      |
| `INTERVAL_SECONDS` | Interval duration for generating load (default 10 mins).      |
| `SPIKE_INTERVAL`   | Minimum interval between guaranteed spikes (default 2 hours). |

Optional: adjust `clients` and `requests_per_client` ranges for normal and spike periods.

## Usage

Run the script:

```bash
python load_generator.py
```

The script will continuously generate load and print:

* Normal load information
* Spike events
* Pause durations between batches
* Request status per client

### Example Output

```
Normal load: 35 clients x 12 requests
Pausing for 134.5 seconds before next batch...
⚡ SPIKE: 150 clients x 40 requests
Pausing for 78.3 seconds before next batch...
```

## Notes

* Recommended to run on an EC2 instance inside your VPC to avoid public internet charges.
* The script uses asynchronous requests, so a single instance can simulate hundreds of clients.
* Make sure your target system can handle the generated load safely.
