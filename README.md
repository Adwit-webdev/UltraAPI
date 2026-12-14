<div align="center">

# UltraAPI

**A lightweight Python web framework, built from scratch to understand the internals of backend engineering.**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![WSGI](https://img.shields.io/badge/Interface-WSGI-475569?style=flat-square)
![Waitress](https://img.shields.io/badge/Server-Waitress-2563EB?style=flat-square)
![HTTP](https://img.shields.io/badge/Protocol-HTTP-0D9488?style=flat-square)
![Status](https://img.shields.io/badge/Status-In%20Development-D97706?style=flat-square)

[Overview](#overview) · [Features](#features) · [Quick Start](#quick-start) · [Architecture](#architecture) · [Examples](#examples) · [Roadmap](#roadmap)

</div>

---

## Overview

UltraAPI is an educational, WSGI-based web framework implemented in Python. Rather than treating a framework as a black box, this project explores how HTTP requests are routed, processed and transformed into responses.

It began as a tutorial-based implementation and is being extended independently with additional HTTP methods, JSON serialization and deserialization, reusable response utilities, and improved HTTP status handling.

The goal is to understand the abstractions behind frameworks such as Flask and FastAPI by implementing a small framework from the ground up.

> **Project status:** Experimental and intended for learning. UltraAPI is not a production-ready replacement for established web frameworks.

## Features

| Capability | Description |
| :--- | :--- |
| WSGI integration | Runs as a callable WSGI application using Waitress. |
| Decorator-based routing | Register handlers using `@ultraapi.get()`, `.post()`, `.put()`, `.patch()` and `.delete()`. |
| Dynamic routes | Extract named and typed URL parameters using the `parse` package. |
| Class-based routing | Register supported HTTP handler functions using `@ultraapi.route()`. |
| Request abstraction | Access request methods, paths, query parameters, raw bodies and parsed JSON. |
| Response abstraction | Generate plain-text, JSON and HTML responses. |
| Middleware | Execute global and route-specific middleware before route handlers. |
| JSON communication | Deserialize incoming JSON and serialize outgoing Python data. |
| HTTP status utilities | Convert recognized integer status codes into WSGI-compatible status strings. |
| Header management | Set or replace HTTP headers with case-insensitive name matching. |
| Basic template rendering | Substitute context variables into HTML templates. |

## Quick Start

### 1. Set up the environment

Clone your copy of the repository, open its root directory and run:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate the virtual environment using `source venv/bin/activate` instead.

### 2. Create an application

```python
# example.py
from main import UltraAPI

ultraapi = UltraAPI()


@ultraapi.get("/hello")
def hello(req, res):
    res.json({"message": "Hello from UltraAPI!"})
```

### 3. Start the server

```bash
waitress-serve --host=127.0.0.1 --port=8080 example:ultraapi
```

Open [http://127.0.0.1:8080/hello](http://127.0.0.1:8080/hello) in a browser or an HTTP client such as Thunder Client.

**Expected response — `200 OK`**

```json
{
  "message": "Hello from UltraAPI!"
}
```

For development, if `watchfiles` is installed, use automatic restarts:

```bash
watchfiles --filter python "waitress-serve --host=127.0.0.1 --port=8080 example:ultraapi"
```

## Architecture

```mermaid
flowchart TD
    A[Client / Frontend] -->|HTTP request| B[Waitress web server]
    B -->|WSGI environ and start_response| C[UltraAPI __call__]
    C --> D[Request object]
    D --> E[Global middleware]
    E --> F{Route and method match?}
    F -->|Yes| G[Local middleware]
    G --> H[Application handler]
    H --> I[Response object]
    F -->|No| J[404 response]
    J --> I
    I --> K[WSGI status, headers and body]
    K --> B
    B -->|HTTP response| A
```

UltraAPI separates framework infrastructure from application business logic. Waitress handles network communication and passes the request through WSGI. UltraAPI constructs the request object, runs middleware, matches a route and invokes its handler. The response object then prepares the HTTP status, headers and encoded body for the server.

### Project structure

```text
UltraAPI/
├── main.py              # Core framework, routing and middleware
├── request.py           # Request abstraction and body parsing
├── response.py          # Response generation and serialization
├── example.py           # Example application and endpoints
├── index.html           # Example HTML template (if included)
├── requirements.txt    # Python dependencies
├── .gitignore           # Local files excluded from Git
└── README.md            # Project documentation
```

## Examples

The following snippets can be added to the example application above. They illustrate the public interface rather than the internal framework implementation.

### Dynamic routing

```python
@ultraapi.get("/users/{id:d}")
def get_user(req, res, id):
    res.json({"user_id": id})
```

A request to `GET /users/42` returns `{"user_id": 42}`. The `:d` path parameter is parsed as an integer.

### Incoming JSON and response serialization

```python
@ultraapi.post("/echo")
def echo(req, res):
    if req.json is None:
        res.json({"error": "Expected a JSON body"}, 400)
        return

    res.json(req.json)
```

Send a request using Thunder Client or `curl` (use `curl.exe` in Windows PowerShell):

```bash
curl -X POST http://127.0.0.1:8080/echo -H "Content-Type: application/json" -d '{"name":"Adwit","active":true}'
```

UltraAPI reads the request body from the WSGI input stream, converts it into a Python object and makes it available through `req.json`. The response method serializes it back into JSON and sets the appropriate Content-Type header. This endpoint echoes data; it does not persist it.

### Middleware

```python
def logger(req):
    print(req.request_method, req.path_info)


# Register globally when creating the application:
# ultraapi = UltraAPI(middlewares=[logger])

# Or register only for a particular route:
@ultraapi.get("/health", middlewares=[logger])
def health(req, res):
    res.json({"status": "ok"})
```

### HTML template rendering

Create `index.html` in the project working directory:

```html
<h1>Welcome, {{ name }}</h1>
```

Register a route:

```python
@ultraapi.get("/home")
def home(req, res):
    res.render("index", {"name": "UltraAPI"})
```

The current renderer is intentionally minimal. It is not a full template engine and should not be used to interpolate untrusted HTML input without proper escaping.

### HTTP methods

| Method | Decorator | Typical application-level purpose |
| :--- | :--- | :--- |
| GET | `@ultraapi.get()` | Retrieve a resource |
| POST | `@ultraapi.post()` | Submit data or create a resource |
| PUT | `@ultraapi.put()` | Replace a resource representation |
| PATCH | `@ultraapi.patch()` | Partially update a resource |
| DELETE | `@ultraapi.delete()` | Remove a resource |

The framework registers and dispatches these methods. Database operations and resource-management logic remain the responsibility of the application developer.

## Roadmap

### Independent extensions

- [x] PUT and PATCH route registration
- [x] JSON response serialization
- [x] Automatic status message conversion
- [x] Basic JSON request body parsing
- [ ] 405 Method Not Allowed and the `Allow` header
- [ ] Middleware short-circuiting
- [ ] HTTP exception handling and malformed JSON responses
- [ ] HEAD and OPTIONS support
- [ ] Complete CRUD example application
- [ ] Automated tests and expanded documentation

### Future exploration

- Request validation and safer body parsing
- Improved query parsing and route matching
- Template escaping and path security
- Building an HTTP server from scratch and exploring WSGI integration

The checked items indicate implementation milestones, not comprehensive test coverage.

## What this project explores

- HTTP request-response lifecycle and WSGI
- Python decorators, closures and callable objects
- Routing, middleware and framework abstractions
- JSON serialization, byte streams and HTTP headers
- Modular design, reusable interfaces and separation of concerns

## Acknowledgements

The initial framework was developed while following **Rivaan Ranawat**’s tutorial: [Create Your Own Backend Framework (like FastAPI, Express, Flask) using Python](https://youtu.be/hA7s-WMFzSE).

Subsequent extensions, including PUT and PATCH routing, JSON request and response handling, and improved HTTP status utilities, are part of an independent learning exercise. Credit goes to Rivaan Ranawat for the original tutorial and foundational implementation.

---

<div align="center">

**Built to understand the backend, not just use it.**

</div>
