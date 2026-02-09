import asyncio
import httpx
from django.http import HttpResponse
from time import sleep

#Exercise 1
async def ex01(request):
    await asyncio.sleep(2)
    return HttpResponse("delayed response")
#Exercise 1 - end

#Exercise 2
def ex02_sync(request):
    sleep(5)
    return HttpResponse("Delayed Sync")

async def ex02_async(request):
    await asyncio.sleep(5)
    return HttpResponse("Delayed Async")
#Exercise 2 - end

#Exercise 3
async def ex3_a():
    await asyncio.sleep(5)
    return 6
async def ex3_b():
    await asyncio.sleep(2)
    return 2
async def ex3_c():
    await asyncio.sleep(4)
    return 4

async def ex03(request):
    res = await asyncio.gather(ex3_a(), ex3_b(), ex3_c())
    big = 0
    for i in res:
        if big < i:
            big = i
    res = big
    print(res)
    return HttpResponse(f"Finish, final response time is {res}")
#Exercise 3 - end

#Exercise 4
async def ex04(request):
    async with httpx.AsyncClient() as client:
        api_get = await client.get("https://httpbin.org/delay/3")
    
    if api_get.status_code == 200:
        return HttpResponse("Ok")
    else:
        return HttpResponse(f"Erro: {api_get.status_code}")
#Exercise 4 - End