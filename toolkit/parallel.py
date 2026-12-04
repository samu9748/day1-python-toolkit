import asyncio
import httpx
from multiprocessing import Pool
from concurrent.futures import ThreadPoolExecutor

URLS = ["https://httpbin.org/get"] * 5


def heavy(n):
    return sum(i * i for i in range(n))


def run_multiprocessing():
    with Pool() as p:
        return p.map(heavy, [2_000_000] * 4)


def fetch(url):
    return httpx.get(url, timeout=10).status_code


def run_threads():
    with ThreadPoolExecutor(max_workers=5) as ex:
        return list(ex.map(fetch, URLS))


async def fetch_async(client, url):
    r = await client.get(url, timeout=10)
    return r.status_code


async def run_async():
    async with httpx.AsyncClient() as client:
        tasks = [fetch_async(client, u) for u in URLS]
        return await asyncio.gather(*tasks)
    