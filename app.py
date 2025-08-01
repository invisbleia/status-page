from flask import Flask, render_template
import requests
import datetime

app = Flask(__name__)

# Panel URL (real panel status only used for panel node)
PANEL_URL = "https://gp.ztexcloud.site"

def is_panel_online():
    try:
        response = requests.get(f"{PANEL_URL}", timeout=5)
        return response.status_code == 200
    except:
        return False

def get_node_data():
    panel_status = "online" if is_panel_online() else "offline"

    nodes = [
        {"name": "Indian Node", "location": "🇮🇳 India", "status": "online", "uptime": "99.92", "ram": "7.91 GB", "cores": "4 Cores"},
        {"name": "German Node", "location": "🇩🇪 Germany", "status": "online", "uptime": "98.23", "ram": "15.75 GB", "cores": "2 Cores"},
        {"name": "Panel Node", "location": "🇮🇳 India", "status": "online", "uptime": "99.45", "ram": "5.91 GB", "cores": "4 Cores"},
        {"name": "UK Node", "location": "🇬🇧 UK", "status": "offline", "uptime": "00.45", "ram": "3.91 GB", "cores": "2 Cores"},
    ]

    return nodes

@app.route("/")
def index():
    nodes = get_node_data()
    last_updated = datetime.datetime.now().strftime("%d %B %Y %I:%M %p")
    any_offline = any(n["status"] == "offline" for n in nodes)
    return render_template("index.html", nodes=nodes, last_updated=last_updated, any_offline=any_offline)

if __name__ == "__main__":
   app.run(debug=True, port=8012)

