from flask import Flask
app = Flask(__name__)
@app.route('/')
def home():
  return "Welcome to Cloud Computing"
if_name_=='__main__':
  app.run(host='0.0.0.0',port=5000)
