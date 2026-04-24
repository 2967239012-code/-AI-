from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from utils.exception import http_exception_handler, integrity_exception_handler, sqlalchemy_exception_handler, \
    general_exception_handler


def register_exception(app):
    app.add_exception_handler(HTTPException,http_exception_handler)
    app.add_exception_handler(IntegrityError,integrity_exception_handler)
    app.add_exception_handler(SQLAlchemyError,sqlalchemy_exception_handler)
    app.add_exception_handler(Exception,general_exception_handler)