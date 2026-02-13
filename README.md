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
- run the command then visit `http://127.0.0.1:8000/`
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
```python
@app.get("/")
async def root():
    await foo()
    return {"Hello": "Hassan"}

```
- to use `await` you must first have `async def`
- not fully covering `await` for now but we will be using `async` for out routes

## User Model
- store list of users and expose an api to interact with that list of users
- fname, lname, mname, gender etc
- use models file to define schema (`models.py`)

```python
from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID, uuid4
from enum import Enum

class Gender(str, Enum):
    male = "male"
    female = "female"
    
class Role(str, Enum):
    admin = "admin"
    user = "user"
    student = "student"

class User(BaseModel):
    id: Optional[UUID] = uuid4
    first_name: str
    last_name: str
    middle_name: Optional[str]
    gender: Gender
    roles: List[Role]
```
### pydantic
- python lib to perform data validation
- declare shape of data as classes with attributes
- import `BaseModel` and extend it 
- so far we defined the model didn't do any validation but pydantic is capable of it (study in depth later)

## Database
- we defined user which we can store in db or list
- For demo: 
```python
    db: List[User] = [
    User(id=uuid4(),
         first_name="Jamila",
         last_name="Ahmed",
         gender=Gender.female,
         roles=[Role.student]
         ),
    User(id=uuid4(),
         first_name="Alex",
         last_name="Jones",
         gender=Gender.male,
         roles=[Role.admin,Role.user]
         )
    ]

```
- for now uuid will change/generate eveytime we restart app
- db with 2 users ready

## HTTP GET Request
- define route to give users from db to client
- endpoint where clients can send get req
    ```python
    @app.get("/api/v1/users")
    async def fetch_users():
        return db
    ```
- availible at `http://127.0.0.1:8000/api/v1/users`
- you get the result as json like:
```json
[
  {
    "id": "f2ce0473-6c8f-4516-8a80-1cb042421718",
    "first_name": "Jamila",
    "last_name": "Ahmed",
    "middle_name": null,
    "gender": "female",
    "roles": [
      "student"
    ]
  },
  {
    "id": "1998c3ff-0084-476f-a4d1-3aa7f76efb5e",
    "first_name": "Alex",
    "last_name": "Jones",
    "middle_name": null,
    "gender": "male",
    "roles": [
      "admin",
      "user"
    ]
  }
]
```
- updated uuid to keep them constant string for now since we not using persistent db

## HTTP POST Request
- sent get req and got back users
- now to add a new user?
```python
@app.post("/api/v1/users")
async def register_user(user: User):
     db.append(user)
     return {"id":user.id}
```
- receives user data type 
- adds it to db
- returns his id
- post req can't be tested in browser direct
- same path "/api/v1/users" since different type (post)

## REST Client
- to test post reqs
- use `Thunder Client` Extenstion
- send get or post
- for post add the json user in the body
- send the req 
- status code `200` recevied meaning `OK`
- the data added to db succesfully
- so now if you `GET` again you will also receive what u just sent
- hence registered user and received id it's assigned

## Swagger Docs and Redoc
- accesible at `http://localhost:8000/docs`
- interactive api documentation profided by swagger
- given by default for all endpoints
- routes can be grouped 
- expand the route, view its schemaa and details
- schemas have HTTPValidationError and ValidationError by default
- other schemas like `User` can be view along with mandatory and optional feilds
- interactive api documentation ie you can `Try it out`
- try it out > execute > copy curl command to hit the get api
``` 
curl -X 'GET' \
  'http://localhost:8000/api/v1/users' \
  -H 'accept: application/json'
```
- you can see result of executing the request
- you can interact directly in the documentation
- for post request you can even see examples schema which you can try out and edit and send

### Redoc
- non interactive api documentation
- has all the enpoints/rountes etc
- provides schema and responses and payloads
- allows to download Open API Spec
- both are documentatioin but swagger better

### HTTP Delete Request
- fetch and add users done
- now deletion
- has a path vairable in path/route
- has the logic inside ie, loop thur users to delete
```python
@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id:UUID):
     for user in db:
          if user.id==user_id:
               db.remove(user)
               return user_id
```
- try it out using swagger docs
- use get route and take one of the id's and then delete it using the delete route
- Problem : even if there is no one in db, the delete endpoint give status code 200 meaning OK
- in reality there was no one in the db and hence no one go deleted
- you aree alway getting 200 OK status code

## HTTP Status Codes + Raising Exceptions
- there are 5 classes of status code : 
- info, succesful, redirection, client error, and server error responses
- each has range in order like 100-199, 200-299 so on
- eg 400-499 is client error responses, where : 
- 400 is bad request (server couldnt understand due to invalid syntax )
- 401 unauthorized
- 403 forbidden
- 404 not found (most common, coulnt find requested resource)
- SO in our case we need to return a 404, since the item we tried to delete cannot be found
- so 200 is not okay it should be 404
- previous delete just has `return` ie a premature exit
- after loop if the condition isn't met it should raise an exception
```python
@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id:UUID):
     for user in db:
          if user.id==user_id:
               db.remove(user)
               return user_id
     raise HTTPException(
          status_code=404,
          detail=f"user with id {user_id} does not exist"
     )
```
- if the loop completes and the user isn't found he doesn't exist
- hence can't be deleted and we return a 404 
- raise exception and pass the status code for the error and the detail for it 

## PUT method (update)
- to update an existing record we use PUT
- to do so we created a new Model `UserUpdateRequest` to update the user
- we pass the id and the Model for update
- set the execption accoridingly and implement updatee logic
```python
class UserUpdateRequest(BaseModel):
    first_name: Optional[str]
    last_name: Optional[str]
    middle_name: Optional[str]
    roles: Optional[List[Role]]

@app.put("/api/v1/users/{user_id}")
async def update_user(user_update: UserUpdateRequest,user_id: UUID):
     for user in db:
          if user.id==user_id:
               if user_update.first_name is not None:
                    user.first_name = user_update.first_name
               if user_update.last_name is not None:
                    user.last_name = user_update.last_name
               if user_update.middle_name is not None:
                    user.middle_name = user_update.middle_name
               if user_update.roles is not None:
                    user.roles = user_update.roles 
               return {"id":user.id}
     raise HTTPException(
          status_code=404,
          detail=f"user with id {user_id} does not exist!"
     )
```