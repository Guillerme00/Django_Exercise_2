import asyncio
from django.http import HttpResponse

async def count():
    for num in range(10,0, -1):
        await asyncio.sleep(0.2)
        print(num)
        
async def data(request):
    await count()  
    return HttpResponse("Hello World")
