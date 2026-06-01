"""Request loggging middleware"""

import logging
import time
from starlette.middleware.base import (
    BaseHTTPMiddleware,
)  # we need to extend to the dispatch function in startlett middleware so that our login logic can be written into the dispatch function
from starlette.requests import Request
from starlette.responses import Response

logger = logging.getLogger(__name__)  # whichever file logger goes to, we get its name


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(
        self, request: Request, call_next
    ) -> Response:  # extend to the imported basehttpmiddleware, request and call_next are parameters in dispatch
        start_time = time.perf_counter()  # logs the loggng time
        response = await call_next(request)  # from preprocessing stge in middleware calls
        duration_ms = round((time.perf_counter() - start_time) * 1000)  # duration of the request
        client_ip = request.client.host if request.client else "-"
        logger.info("%s %s %s %s %dms", client_ip, request.method, request.url.path, response.status_code, duration_ms)
        return response
