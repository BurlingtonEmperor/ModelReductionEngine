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

from reductor import *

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

@app.route('/algdiff_single', methods=["POST"])
def algdiff_single():
  user_input = request.get_json()
  algdiff_eq = user_input.get("algdiff_eq")
  state_var = user_input.get("state_var")
  ind_var = user_input.get("ind_var")

  model_node = parse_algdiff_symbol(algdiff_eq, state_var_name=str(state_var), indep_var_name=str(ind_var))

  return_list = [
      str(model_node['formatted_ode']),
      str(model_node['symbolic_solution']),
      str(model_node['rhs_expression'])
  ]

  return jsonify(return_list)

def begin_window():
  l_app = QApplication(sys.argv)

  window = MiniBrowser(URL)
  window.show()

  sys.exit(l_app.exec())

if __name__ == '__main__':
  Timer(1, begin_window).start()
  socketio.run(app, port=5008, debug=True, use_reloader=False)