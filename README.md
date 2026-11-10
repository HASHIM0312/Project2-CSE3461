# Proxy Servers, Web Caching, and Traffic Forwarding Demonstration

## High-Level Overview
This project demonstrates how proxy servers intercept network traffic and use caching to reduce latency and bandwidth consumption. We are building a custom, containerized network using Python and Docker. 

The architecture consists of three custom components:
1. **A Web Server** that simulates network latency (an artificial 2-second delay).
2. **A Caching Proxy** that intercepts requests, serves data from its local cache if available, or forwards the request to the server if not.
3. **A Client Benchmarker** that automatically requests data multiple times and calculates the latency difference between cache misses and cache hits.

**Fulfilling the Rubric:**
* **Observable Behavior:** We will use Wireshark to monitor the Docker bridge network. We will visually demonstrate that on a cache miss, packets travel from Proxy to Server. On a cache hit, packets stop at the Proxy, proving the cache intercepted the traffic.
* **Numerical Comparison:** The Client Benchmarker will output a terminal table comparing the latency of the first request (~2.0 seconds) against subsequent requests (~0.01 seconds), satisfying the performance comparison requirement.

---

## The Network Contract
To work asynchronously without waiting on each other, the team must adhere strictly to these network rules:
* **Server Port:** 5000
* **Proxy Port:** 8080
* **Target Endpoint:** `/data`

---

## Task Assignments & Steps

### Person 1: The Client Benchmarker
**Goal:** Build a script that requests data, measures how long the request takes, and formats the output into a readable numerical performance comparison.

**Steps:**
1. Create a Python script utilizing an HTTP library (like `requests`).
2. Write a loop that makes 4 to 5 consecutive GET requests to a target URL provided via command-line arguments.
3. Use a timer function to record the exact start and end time of each individual request.
4. Calculate the total latency for each iteration and print the results in a formatted terminal table (e.g., Iteration Number | Latency in Seconds | HTTP Status).
5. **How to test independently:** Run your script locally and point it at a public API testing endpoint (like `httpbin.org`) to ensure your timers and table formatting work correctly. 

### Person 2: The Delayed Web Server
**Goal:** Build a simple backend API that artificially delays its responses to simulate a slow network or heavy database query.

**Steps:**
1. Choose a lightweight web framework (like Flask, FastAPI, or the built-in Python `http.server`).
2. Create a single route listening on `/data` on Port 5000.
3. Import a time library and force the thread to sleep for exactly 2 seconds when the route is hit.
4. After the sleep completes, return a simple JSON payload (e.g., `{"message": "Hello from the server!"}`).
5. **How to test independently:** Run the server locally. Open your web browser, navigate to `http://localhost:5000/data`, and verify that the browser spins for exactly 2 seconds before displaying the JSON text.

### Person 3: The Caching Proxy
**Goal:** Build a middleman server that stores previous responses in memory and serves them instantly to avoid hitting the slow backend server.

**Steps:**
1. Create a Python server that listens for incoming HTTP requests on Port 8080.
2. Initialize an empty dictionary to act as the in-memory cache.
3. Write the request handling logic: When a request comes in, check if the requested URL already exists as a key in the dictionary.
4. **Cache Hit:** If it exists, immediately return the stored value to the client.
5. **Cache Miss:** If it does not exist, make an outbound HTTP request to the actual backend server (Port 5000). Wait for the response, save it to the dictionary, and then return it to the client.
6. **How to test independently:** Run the proxy locally. Hardcode the forwarding address to a safe public API. Use a browser to hit your proxy on Port 8080, and verify it fetches the public site's data and stores it.

### Person 4: Docker Orchestration & Wireshark Analysis
**Goal:** Containerize the three Python scripts, link them on a virtual network, and capture the final rubric requirements.

**Steps:**
1. Write a simple `Dockerfile` for each of the three Python scripts once your teammates provide them.
2. Write a `docker-compose.yml` file that builds the three containers and places them on a shared bridge network. Ensure the Proxy maps Port 8080 to the host machine.
3. Run the environment and execute the Client script to ensure the containers can talk to each other.
4. Open Wireshark and set it to listen to the Docker virtual network interface (usually named `docker0` or similar). 
5. Filter the Wireshark traffic to only show packets going to the Server container's IP address.
6. **The Demonstration:** Start a screen recording. Run the Client script. Show the terminal outputting the slow first request and fast subsequent requests side-by-side with Wireshark showing packets stopping at the Proxy. Save the screenshots for the final submission.
