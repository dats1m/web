from flask import Flask, render_template
from .weather import weather_city
from .python_org_news import get_events
from .python_org_news import get_python_news


def create_app():
    app = Flask(__name__)
    app.config.from_pyfile("config.py")
    
    @app.route("/")
    def index():
        title = "Новости Python"
        weather = weather_city(app.config["WEATHER_DEFAULT_CITY"])
        news_list = get_python_news()
        new_events = get_events()
        return render_template("index.html", page_title = title, weather_text = weather, news_list = news_list,new_events = new_events)

    return app