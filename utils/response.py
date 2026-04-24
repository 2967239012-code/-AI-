from fastapi.encoders import jsonable_encoder
from starlette.responses import JSONResponse
def successResponse(message:str,data=None):
    return {
        "code":200,
        "message":message,
        "data":data
    }
    #return JSONResponse(content=jsonable_encoder(context))