import asyncio
import aiohttp
import random
import time
import os

TARGET_URL = os.getenv("ENDPOINT", "https://ratingo.ca")
AVERAGE_REQUESTS = 1000
INTERVAL_SECONDS = 600 
SPIKE_INTERVAL = 2 * 60 * 60

last_spike_time = 0

async def send_request(session, client_id, request_id):
    try:
        async with session.get(TARGET_URL, ssl=False) as response:
            print(f"[Client {client_id}][Req {request_id}] Status: {response.status}")
    except Exception as e:
        print(f"[Client {client_id}][Req {request_id}] Error: {e}")

async def client_simulation(client_id, num_requests):
    async with aiohttp.ClientSession() as session:
        for i in range(num_requests):
            await send_request(session, client_id, i)
            await asyncio.sleep(random.uniform(0.01, 0.5))

async def load_generator():
    global last_spike_time
    while True:
        now = time.time()
        if random.random() < 0.15 or (now - last_spike_time) > SPIKE_INTERVAL:
            clients = random.randint(100, 200)
            requests_per_client = random.randint(10, 50)
            print(f"⚡ SPIKE: {clients} clients x {requests_per_client} requests")
            last_spike_time = now
        else:
            clients = random.randint(20, 50)
            requests_per_client = random.randint(5, 15)
            print(f"Normal load: {clients} clients x {requests_per_client} requests")

        tasks = [client_simulation(c, requests_per_client) for c in range(clients)]
        await asyncio.gather(*tasks)

        pause = random.uniform(60, 300)
        print(f"Pausing for {pause:.1f} seconds before next batch...")
        await asyncio.sleep(pause)

if __name__ == "__main__":
    print(f"Starting load generator targeting {TARGET_URL}")
    asyncio.run(load_generator())
