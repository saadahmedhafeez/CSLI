from fastapi.responses import JSONResponse
from starlette import status


def base_response():
    return {
        "status": 200,
        "system_status": "",
        "data": "",
        "message": "",
        "system_error_message": ""
    }


def success_message(msg: str):
    resp = base_response()
    resp["status"] = 200
    resp["system_status"] = status.HTTP_200_OK
    resp["message"] = msg
    return JSONResponse(content=resp, status_code=status.HTTP_200_OK)



def success(data):
    resp = {
        "status": 200,
        "system_status": status.HTTP_200_OK,
        "data": data,
        "message": "Success",
        "system_error_message": ""
    }
    return JSONResponse(content=resp, status_code=status.HTTP_200_OK)


def created(data):
    resp = base_response()
    resp["status"] = 201
    resp["system_status"] = status.HTTP_201_CREATED
    resp["data"] = data
    resp["message"] = "Successfully Created"
    return JSONResponse(content=resp, status_code=status.HTTP_201_CREATED)


def updated(data):
    resp = base_response()
    resp["status"] = 200
    resp["system_status"] = status.HTTP_200_OK
    resp["data"] = data
    resp["message"] = "Updated Successfully"
    return JSONResponse(content=resp, status_code=status.HTTP_200_OK)


def deleted(data):
    resp = base_response()
    resp["status"] = 200
    resp["system_status"] = status.HTTP_200_OK
    resp["data"] = data
    resp["message"] = "Deleted Successfully"
    return JSONResponse(content=resp, status_code=status.HTTP_200_OK)


def error_message(msg: str):
    resp = base_response()
    resp["status"] = 400
    resp["system_status"] = status.HTTP_400_BAD_REQUEST
    resp["message"] = msg
    resp["system_error_message"] = msg
    return JSONResponse(content=resp, status_code=status.HTTP_400_BAD_REQUEST)


def not_found(var: str):
    resp = base_response()
    resp["status"] = 404
    resp["system_status"] = status.HTTP_404_NOT_FOUND
    resp["message"] = f"This {var} does not exist in database"
    return JSONResponse(content=resp, status_code=status.HTTP_404_NOT_FOUND)


def validation_error(msg: str, errors: dict):
    resp = base_response()
    resp["status"] = 400
    resp["system_status"] = status.HTTP_400_BAD_REQUEST
    resp["message"] = msg
    resp["system_error_message"] = errors
    return JSONResponse(content=resp, status_code=status.HTTP_400_BAD_REQUEST)


def success_with_missing(data=None, missing_ids=None, message="Success"):
    return JSONResponse(
        content={
            "status": 200,
            "system_status": 200,
            "data": data or [],
            "missing_ids": missing_ids or [],
            "message": message,
            "system_error_message": ""
        },
        status_code=status.HTTP_200_OK
    )
