from main import UltraAPI
def global_middleware (request):
    print ("This is the global middleware so should print before any route")

def local_middleware(request):
    print("This is local middleware")

ultraapi=UltraAPI(middlewares=[global_middleware])


# @ultraapi.get('/users')
# def get_users(req,res):
#     users = [
#         {"name": "Adwit", "age": 20},
#         {"name": "Vajra", "age": 21}
#     ]
#     res.json(users)


# @ultraapi.get('/users/{id}', middlewares=[local_middleware])
# def get_users(req, res, id):
#     res.send(400,404)

# @ultraapi.post('/users/{id}', middlewares=[local_middleware])
# def post_users(req,res, id):
#     res.send("Hey There","201")

# @ultraapi.delete('/users/{id}', middlewares=[local_middleware])
# def delete_users(req,res, id):
#     res.send(f"succefully deleted {id}")

# @ultraapi.put('/users/{id}', middlewares=[local_middleware])
# def replace_users(req, res, id):
#     res.send(f"Relpacing user {id}")

# @ultraapi.patch('/users/{id}', middlewares=[local_middleware])
# def update_users(req, res, id):
#     res.send(f"Succefully patched {id}")


# @ultraapi.route('/users')
# class User:
#     def __init__(self)->None:
#         pass
#     def get(req,res):
#         print(req.queries)

#     def post(req,res):
#         res.render("example", {"name":"Adwit","message" : "Hello there" })


@ultraapi.get("/test/json")
def test_json(req, res):
    res.json({
        "name": "Adwit",
        "age": 20,
        "active": True,
        "error": None
    })


@ultraapi.get("/test/list")
def test_list(req, res):
    res.json(["Python", "JavaScript", "Flutter"])


@ultraapi.post("/test/create")
def test_create(req, res):

    print(req.body)
    print(req.json)
    print(type(req.json))

    res.json(req.json, 201)


@ultraapi.get("/test/error")
def test_error(req, res):
    res.json({"error": "User not found"}, 404)


@ultraapi.get("/test/text")
def test_text(req, res):
    res.send("Hello World")