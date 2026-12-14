import json
from collections import defaultdict


class Request:
    def __init__(self, environ)->None:
        self.queries = defaultdict()
        for key, val in environ.items():
            setattr(self, key.replace(".","_").lower(), val)

        #'id=1234&name=Adwit'
        if self.query_string:
            req_queries = self.query_string.split("&")

            for query in req_queries:
                query_key, query_value = query.split("=", 1)

                self.queries[query_key] = query_value
        self.parse_body(environ)
    def parse_body(self,environ):
        self.json=None
        self.body = b""
        content_type = environ.get("CONTENT_TYPE") or ""
        content_type = content_type.split(";")[0].strip().lower()
        content_length = int(environ.get("CONTENT_LENGTH") or 0)
        if content_length >0:
            self.body= environ["wsgi.input"].read(content_length)
            if content_type == "application/json" :#confused like how to acess content type but did this
                self.json= json.loads(self.body)

