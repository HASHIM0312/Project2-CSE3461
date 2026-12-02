# Proxy Servers, Web Caching, and Traffic Forwarding

CSE 3461 — Group Project 2

## Overview

This project demonstrates HTTP caching and its impact on latency and network traffic using three Docker containers:

- **Server (5000):** Returns data after a 2-second delay.
- **Proxy (8080):** Forwards uncached requests and stores responses in memory.
- **Client:** Sends repeated GET requests and measures latency.

## Implementation Instructions

Install Docker Desktop and Wireshark. From the project directory, run:

```bash
docker compose up -d --build server proxy
docker compose run --rm client
```

The client requests `/data` through the proxy. The first request is forwarded to the server; subsequent requests are served from the cache.

## In-Class Demo

1. Reset the proxy cache:

   ```bash
   docker compose restart proxy
   ```

2. Start Wireshark on the isolated Docker network and apply this display filter:

   ```text
   tcp.port == 5000 || tcp.port == 8080
   ```

3. Run the benchmark:

   ```bash
   docker compose run --rm client
   ```

4. Show the latency difference: approximately 2 seconds for a cache miss versus 0.01 seconds for cache hits.
5. In Wireshark, show that only the first request reaches the origin server by filtering `tcp.port == 5000`. Use `demo.pcap` as a backup if live capture fails.

## Cleanup

```bash
docker compose down
```
