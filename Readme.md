
df = pd.DataFrame([weather])
table_html = df.to_html(index=False)

| safe tells Jinja:

“This is already HTML — don’t escape it”



📌 Pandas creates this HTML internally:

<table>
  <thead>
    <tr>
      <th>City</th>
      <th>Condition</th>
      <th>Avg Temp</th>
      ...
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>London</td>
      <td>clear sky</td>
      <td>6.9</td>
      ...
    </tr>
  </tbody>
</table>


Gunicorn
Production WSGI server
Required for Kubernetes / Docker
Replaces app.run(debug=True)


gunicorn -b 0.0.0.0:5000 main:app
 where;
 main: Python file main.py
 app: Flask object app = Flask(__name__)