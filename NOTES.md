# FastAPI

## [Why](https://youtu.be/8SdR5i3ZoqE?si=2PY8BITpCEGtjjBj)
1. very fast, exceptional speed due to 2 components:
    - starlight : handles https reqs async, serve more reqs at same time lowering response time 
    - pydantic : for data parsing and validations, ensuring incoming and outgoing request are validated and correct (also very fast)

2. easy to learn:
    - auto documentation with swagger 
    - uses python type and function definations genrating swagger ui
    - allowing interactive and intercative documemnation
    - aids in documentaion, debugging and validation

3. integration with other libs/frameworks
    - easily emmbed things into fast api
    - very compatible with ORM's etc

4. async programming:
    - supports asynchronus programming
    - handling multiple tasks and data concurently
    - ideal for apps with realtime and high concurrecy and quick responses

5. security:
    - deals with infrastructure + authenctication and authoriazation
    - advanced sec and authetication and authoriation
    - easy integration of Oauth2 , openidconnect etc 
    - essestial for modern web 
    - complex auth systems, token based(jwt) or enterprise grade auth systems
    - easily implement control access and role based permissions


## [Amigoscode Tutorial](https://youtu.be/GN6ICac3OXY?si=ohYOukbP3ZvQWTq6)

## Structure:
![alt text](media/sample_api_structure.png)

## What is FastAPI:
- framework for buidling API's
- goodstuff from famous frameworks to python
- robust, easy and fast
- fastapi is the framework to make the api
- uvicorn  needed to server the api
- uses UVICORN server :
    - very fast ASGI server (aysnchronus service gateway interface)
    - intended to provide a standard interface between aync capable python wbe servers, framewrks and apps
    - very lightweigh async server for python
- fast api + uvicorn are ready for production

## installlation
```bash
pip install fastapi "uvicorn[standard]"

```

