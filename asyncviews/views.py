import asyncio
import httpx
import time
from django.http import HttpResponse

async def http_call_async():
    for num in range(1, 10):
        await asyncio.sleep(1)
        print(f"Async: {num}")
    async with httpx.AsyncClient() as client:
        r = await client.get("https://httpbin.org/")
        print(f"Async Req: {r.status_code}")

def http_call_sync():
    for num in range(1, 10):
        time.sleep(1)
        print(f"Sync: {num}")
    r = httpx.get("https://httpbin.org/")
    print(f"Sync Req: {r.status_code}")

async def async_view(request):
    asyncio.create_task(http_call_async()) 
    return HttpResponse("Resposta independente do processamento. A tarefa continua rodando no servidor.")

def sync_view(request):
    http_call_sync()
    return HttpResponse("Resposta dependente do processamento. O usuário teve que esperar tudo terminar.")