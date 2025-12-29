from flask import Flask,render_template
import pandas as pd
from flaskweather import get_weather

app=Flask(__name__)
@app.route('/')
def home():
    weather=get_weather("london")
    return render_template('home.html',weather=weather)

@app.route('/panda')
def homepanda():
    weather=get_weather("london")
    if weather:
        df=pd.DataFrame([weather])
        table_html = df.to_html(
            index=False,
            border=0,
            classes="weather-table"
        )
    else:
        table_html = None
    return render_template('home-panda.html',table=table_html)

# Uncomment below lines if you are using Standalone server or using VS code env
# COmment: If docker build and gunicorn wsgi server will handle this and load app directly
# if __name__ == '__main__':
#     app.run(debug=True)
