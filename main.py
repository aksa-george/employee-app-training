from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import logging 
from middleware import configure_middleware
from employees.router import router as employee_router
from department.router import router as department_router
from auth.router import router as auth_router
from addresses.router import router as address_router
from config import settings
from exceptions import NotFoundException
from exceptions.handlers import register_exception_handlers

#--------------------------------------------------------------
#                   Logging
#----------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO, #
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)



app = FastAPI(           #you can customise title, description and version that is seen on top of swagger
    title=" Keyvalue Employee App", 
    description="This is a simple employee app",
    version= "0.1.0",
    docs_url="/docs",
)

configure_middleware(app)
register_exception_handlers(app)



app.include_router(employee_router)
app.include_router(department_router)
app.include_router(auth_router)
app.include_router(address_router)



# @app.exception_handler(NotFoundException)
# async def not_found_error_handler(request:Request, exc: NotFoundException):
#     return JSONResponse (    
#         status_code = 400,
#         content = {"detail": str(exc)}
# )




@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "env": settings.app_env, "debug": settings.debug}


