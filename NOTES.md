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
python3 -m venv venv
source venv/bin/activate
pip install fastapi "uvicorn[standard]"

```
## Hello World 
### App
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"Hello": "World"}
```
### Run
```bash
uvicorn main:app --reload
```
- main : name of module (main.py)
- app : instance of app we defined
- reload : parameter so server reloads when u make changes
- run the command then visit `http://127.0.0.1:8000/
- now changes reflect without having to restart server
- terminal shows `127.0.0.1:34714 - "GET / HTTP/1.1" 200 OK` meaning GET request to root with status code 200 which means OK

## HTTP Request Methods
- define a set of request methds to indicate the desired action to be perfromed for a given resource

### GET
- requests a representation of the specified resource
- should only be used to retrive data
- `app.get()` defined it as GET http method and the `{"Hello": "World"}` was the data returned in our case
- can verify in browser network>click on req>response and u can see the data sent back
- other details about api and api call can be seen as well
- status 200 = OK and 404 = error eg when route not defined

### HEAD
- asks for response identical to get but without the response body

### POST
- used to submit an entity to a specified resource

### PUT
- used to replace all current representaitons of target resource
- used to update

### DELETE
- delete specified resource

### other less common include
- CONNECT
- OPTIONS
- TRACE
- PATCH
- etc

## ASGI Specification/Documentation
- (aysnchronus service gateway interface)
- sometimes we want method to wait for asynchronus computation