Here is a comprehensive `README.md` file summarizing the installation, configuration, and usage for your project setup.

```markdown
# Tuya Art-Net DMX Bridge & Web Controller

A low-latency bridge written in Python that translates Art-Net DMX512 packets from **Lightkey** into local network commands for **Tuya RGB+CCT smart bulbs**. It includes an automated setup pipeline and a responsive, row-selectable FastAPI web dashboard with automatic DMX takeover.

---

## Features

* **Real-time DMX to Tuya Bridge:** Listens on Art-Net UDP Port `6454` with persistent TCP sockets for fast, reliable bulb communication.
* **Smart RGB + CCT Delta Tracking:** Automatically toggles bulbs between RGB Color mode and White/CCT mode depending on which sliders move in Lightkey.
* **Port Sharing:** Configured with `SO_REUSEPORT` for macOS, allowing Lightkey and the bridge to run on the same Mac simultaneously.
* **FastAPI Web Dashboard:** Web interface (`http://localhost:8000`) for firing quick color and white presets across selected rows (Rows 1–4).
* **Automatic Takeover:** Interacting with Lightkey instantly breaks web overrides and returns control to the DMX console.

---

## Prerequisites

* **macOS** with [Lightkey](https://lightkeyapp.com) installed.
* **Python 3.10+**
* A **Tuya Developer Account** (linked to your Tuya / Smart Life app account).

---

## Installation

1. **Navigate to your project directory:**
   ```bash
   cd ~/Desktop/kirkostuya

```

2. **Set up and activate a Python Virtual Environment:**
```bash
python3 -m venv .venv
source .venv/bin/activate

```


3. **Install required dependencies:**
```bash
pip install tinytuya fastapi uvicorn anyio

```



---

## Configuration & Setup

### Step 1: Fetch Cloud Local Keys

Run the Tuya Wizard to pull your API keys and output `devices.json`:

```bash
python -m tinytuya wizard

```

*Follow the on-screen prompts to enter your Tuya Developer API credentials.*

### Step 2: Generate `light_config.json`

Run the config generator to map your 5-channel fixture spacing and pair devices with their local keys:

```bash
python generate_config.py

```

This produces `light_config.json`, assigning each fixture a 5-channel block (DMX 1, 6, 11, etc.).

---

## Lightkey Configuration

### 1. DMX Output Setup

1. Open **Lightkey > Preferences > DMX Output**.
2. Click **+** and select **Art-Net**.
3. Set **IP Address** to `127.0.0.1` and **Universe** to `0`.

### 2. Custom Fixture Profile

1. Open the **Fixture Editor** in Lightkey and create a new fixture named **Tuya Smart Bulb**.
2. Set up **5 Channels** in this exact order:
* **Ch 1:** Dimmer (Intensity)
* **Ch 2:** Red (Color -> Red)
* **Ch 3:** Green (Color -> Green)
* **Ch 4:** Blue (Color -> Blue)
* **Ch 5:** Color Temperature (Variable, DMX 0–255, 2700 K–6500 K)



### 3. Patching

Patch your 20 fixtures sequentially starting at **DMX Address 1** (e.g., `row1_1` at DMX 1, `row1_2` at DMX 6, `row1_3` at DMX 11, etc.).

---

## Running the Bridge

Start the bridge script from your terminal:

```bash
python tuya_artnet_bridge.py

```

* **Lightkey Control:** Drive your lights directly from Lightkey using cues, color wheels, or CCT sliders.
* **Web Dashboard:** Open `http://localhost:8000` in any browser to select specific rows and trigger manual color or white temperature presets. Touching any control in Lightkey will immediately take control back from the web dashboard.

---

## Upcoming Roadmap

* Integration with **Shelly Bluetooth light switches** for physical wall control.

