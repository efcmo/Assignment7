import requests
import json

def geocode_address(api_key, address):
    url = f"https://api.openrouteservice.org/geocode/search?api_key={api_key}&text={address}"
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        if data["features"]:
            coords = data["features"][0]["geometry"]["coordinates"]
            return coords
        else:
            print("No results found for address:", address)
            return None
    else:
        print("Error geocoding address:", r.status_code)
        return None

def get_directions(api_key, start, end):
    url = "https://api.openrouteservice.org/v2/directions/driving-car"
    headers = {"Authorization": api_key, "Content-Type": "application/json"}
    body = {"coordinates": [start, end]}
    r = requests.post(url, json=body, headers=headers)
    if r.status_code == 200:
        return r.json()
    else:
        print("Error:", r.status_code)
        return None

def display_directions(data):
    if data and "routes" in data:
        route = data["routes"][0]
        seg = route["segments"][0]
        dist = seg["distance"] / 1000
        dur = seg["duration"] / 60
        print(f"\nRoute Summary:")
        print(f"Distance: {dist:.2f} km")
        print(f"Duration: {dur:.2f} minutes\n")
        for step in seg["steps"]:
            inst = step["instruction"]
            d = step["distance"]
            print(f"{inst} ({d:.1f} m)")
        print()
    else:
        print("No valid route data found.")

def main():
    api_key = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImFkMzExNDZkOGIyNjQwNTY4Njk4YmJiZTUzZjRlMDFlIiwiaCI6Im11cm11cjY0In0="
    while True:
        start_addr = input("\nStarting location (or 'quit' to exit): ").strip()
        if start_addr.lower() in ["quit", "q"]:
            break
        end_addr = input("Destination (or 'quit' to exit): ").strip()
        if end_addr.lower() in ["quit", "q"]:
            break
        start_coords = geocode_address(api_key, start_addr)
        end_coords = geocode_address(api_key, end_addr)
        if start_coords and end_coords:
            data = get_directions(api_key, start_coords, end_coords)
            display_directions(data)

if __name__ == "__main__":
    main()
