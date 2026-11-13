from flask import Flask, render_template, request, jsonify;
from flask_socketio import SocketIO, emit;

import subprocess
import sys

import json
import re

from PyQt6.QtCore import QUrl, Qt
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWebEngineCore import QWebEngineProfile
from PyQt6.QtWebEngineWidgets import QWebEngineView

from threading import Timer;

class MiniBrowser(QMainWindow):
  def __init__(self, url):
    super().__init__()
        
    self.setWindowTitle("DOC Lab Model Reduction Engine (Dawn Vulture)")
    self.resize(1280, 720)  
        
    self.browser = QWebEngineView()
    self.browser.setUrl(QUrl(url))
        
    self.browser.setContextMenuPolicy(Qt.ContextMenuPolicy.NoContextMenu)
        
    self.setCentralWidget(self.browser)

URL = "http://127.0.0.1:5008"
app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
  return render_template("index.html")

@app.route('/llm_comm', methods=["POST"])
def llm_comm ():
  message_json = request.get_json()

  prompt = message_json.get("llm_prompt")
  mode_set = message_json.get("rubric")
  template_id, confidence = stc.offline_match(prompt)

  if mode_set == "1":
    return stc.offline_fallback(prompt)

  if not template_id or confidence < stc.threshold:
    request_generated_stc(prompt)
    return "Error: Template not found in database. Creating new template..."
    
  template_data = stc.templates[template_id]
  required_slots = template_data["slots"]

  system_prompt = (
    "You are an automated parameter extractor for Standard Template Constructs (STC). "
    "Your only job is to extract values from the user prompt to fill the requested slots. "
    "Return ONLY a valid JSON object mapping the slot names to their extracted values. No markdown formatting, no conversational text."
  )

  processed_prompt = f"Template Slots Needed: {required_slots}\nUser Request: {prompt}"

  response = client.chat.completions.create(
    model="local-model",
    messages=[
        {"role" : "system", "content" : system_prompt},
        {"role" : "user", "content" : processed_prompt}
    ],
    response_format={"type": "json_object"}, # Forces strict JSON output
    temperature=0.0
  )

  llm_output_json = response.choices[0].message.content
  slot_values = json.loads(llm_output_json)

  final_code = stc.render_template(template_id, slot_values)
  return final_code

def begin_window():
  l_app = QApplication(sys.argv)

  window = MiniBrowser(URL)
  window.show()

  sys.exit(l_app.exec())

if __name__ == '__main__':
  Timer(1, begin_window).start()
  socketio.run(app, port=5002, debug=True, use_reloader=False)