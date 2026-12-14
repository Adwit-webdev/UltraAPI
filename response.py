from http import HTTPStatus
import json
import re


class Response :
    def __init__(self,status_code="404 Not Found", text="Route Not Found!") ->None :
        self.set_status(status_code)
        self.text = text
        self.headers = [("Content-Type", "text/plain; charset=utf-8")]

    def as_wsgi(self, start_response):
        start_response(self.status_code,self.headers)
        return [self.text.encode("utf-8")]

    def set_header(self,name,value):
        for index, header in enumerate(self.headers):
            if header[0].lower()==name.lower():
                self.headers[index]=(name,value)
                return
        self.headers.append((name,value))

    def set_status(self,status_code):
        if isinstance(status_code,int):
            self.status_code=f"{status_code} {HTTPStatus(status_code).phrase}"
        elif isinstance(status_code,str):
            self.status_code=status_code
        else:
            raise ValueError("Invalid Status Code!")        
    
    def send(self,text="", status_code="200 OK"):
        if isinstance(text,str):
            self.text=text
        else:
            self.text=str(text)

        self.set_status(status_code)
        self.set_header("Content-Type", "text/plain")

    def render(self, template_name, context=None):

        if context is None:
            context = {}
        
        path=f"{template_name}.html"
        with open(path) as fp:
            template =fp.read()

            for key, value in context.items():
                template = re.sub(r'{{\s*' + re.escape(key) + r'\s*}}',str(value), template)

        self.set_header("Content-Type", "text/html")
        self.text = template
        self.status_code = "200 OK"

    def json(self, data , status_code="200 OK")->None:

        self.text=json.dumps(data)

        self.set_status(status_code)

        self.set_header("Content-Type", "application/json")

        