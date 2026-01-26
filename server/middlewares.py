from fastapi import Request, HTTPException, status, exceptions
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
import time


class RequestProccessTime(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        print(request.headers)
        start_time = time.time()
        print("start: ", start_time)
        response = await call_next(request)
        process_time = time.time()-start_time
        print("process-time: ", process_time)
        response.headers["developer"] = "Umed Rajabzoda"
        response.headers["X-process-time"] =  str(process_time)
        
        return response


async def request_proccess_time_middleware(request:Request, call_next):
    print(request.headers)
    start_time = time.time()
    print("start: ", start_time)
    response = await call_next(request)
    process_time = time.time()-start_time
    print("process-time: ", process_time)
    response.headers["developer"] = "Umed Qurbonov"
    response.headers["X-process-time"] =  str(process_time)
    return response

# async def authentication_middleware(request:Request, call_next):
#     response = await call_next(request)
#     return response

