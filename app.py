from flask import Flask
import requests
from jinja2 import Template
from werkzeug.security import generate_password_hash
import yaml
import click
from PIL import Image

app = Flask(__name__)

@app.route("/")
def index():
    config = yaml.safe_load("project: SCA Python Lab")
    request = requests.Request("GET", "https://example.com").prepare()
    password_hash = generate_password_hash("test-password")
    image = Image.new("RGB", (100, 100), "blue")

    template = Template(
        "{{ project }} | URL: {{ url }} | Image: {{ size }}"
    )

    return template.render(
        project=config["project"],
        url=request.url,
        size=image.size
    )

if __name__ == "__main__":
    with app.test_client() as client:
        click.echo(client.get("/").get_data(as_text=True))
