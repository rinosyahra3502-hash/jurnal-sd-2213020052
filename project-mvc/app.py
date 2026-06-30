from views.dashboard_component import render_dashboard

# Simulasi State
app_state = {
    "items": [],
    "is_loading": True
}

def update_state(new_data):
    app_state["items"] = new_data
    app_state["is_loading"] = False

if __name__ == "__main__":

    print("Loading data...")
    render_dashboard(app_state["items"], app_state["is_loading"])

    # Simulasi data dari Backend
    mock_data = [
        {"id": 101, "name": "Produk A"},
        {"id": 102, "name": "Produk B"}
    ]

    update_state(mock_data)

    print()
    render_dashboard(app_state["items"], app_state["is_loading"])

import os

# Membaca environment variable
user_name = os.getenv("APP_USER", "Guest")
app_env = os.getenv("APP_ENV", "development")

if __name__ == "__main__":
    print(f"Halo {user_name}!")
    print("Aplikasi ini berjalan di dalam kontainer Docker.")
    print(f"Environment : {app_env}")