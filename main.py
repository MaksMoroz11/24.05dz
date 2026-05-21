from waitress import serve

from pprint import pprint


def app(environ, start_response):
    pprint(environ)
    headers = [
        ("Encoding", "utf-8"),
    ]
    start_response("200 OK", headers)
    page = f"<h1>Hello!</h1>\n\t<h2>Info about this request:</h2>\n<ol>"
    for key, value in environ.items():
        if (key.find('wsgi') + key.find('waitress')) > -2: continue
        page += f"<li>{key}\t:\t{value}</li>\n"
    page += "</ol>"
    return [page.encode()]

serve(app)