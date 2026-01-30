import requests
import os
import json

BASE_URL = "http://localhost:8000/api/v1"

def test_diagnosis(category, image_path):
    print(f"\n--- Testing {category.upper()} Diagnosis ---")
    if not os.path.exists(image_path):
        print(f"Error: Image not found at {image_path}")
        return

    url = f"{BASE_URL}/diagnosis/analyze?diagnosis_type={category}"
    with open(image_path, 'rb') as f:
        files = {'file': (os.path.basename(image_path), f, 'image/jpeg')}
        response = requests.post(url, files=files)
    
    if response.status_code == 200:
        result = response.json()
        print(f"Success!")
        print(f"Detected: {[c['name'] for c in result.get('conditions', [])]}")
        print(f"Confidence: {result.get('confidence', 0):.2f}")
        print(f"Method: {result.get('method', 'unknown')}")
        if 'ayurvedic_remedies' in result:
            print(f"Remedies found: {len(result['ayurvedic_remedies'])}")
    else:
        print(f"Failed with status {response.status_code}")
        print(response.text)

def test_medicine_scanner(image_path):
    print(f"\n--- Testing MEDICINE Scanner ---")
    if not os.path.exists(image_path):
        print(f"Error: Image not found at {image_path}")
        return

    url = f"{BASE_URL}/medicine/scan"
    with open(image_path, 'rb') as f:
        files = {'file': (os.path.basename(image_path), f, 'image/jpeg')}
        response = requests.post(url, files=files)
    
    if response.status_code == 200:
        result = response.json()
        print(f"Success!")
        print(f"Medicine: {result.get('medicine_name')}")
        print(f"Confidence: {result.get('confidence', 0):.2f}")
    else:
        print(f"Failed with status {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    # Test cases
    tests = [
        ("skin", "data/skin_images/Acne/acne.jpeg"),
        ("eye", "data/eye_images/conjunctivitis/conjunctivitis.jpeg"),
        ("tongue", "data/tounge/atrophic_glossitis/atrophic glossitis.jpeg"),
        ("nail", "data/nail_images/brittle_nails/brittle nails.jpeg")
    ]
    
    for category, path in tests:
        test_diagnosis(category, path)
    
    # Test medicine scanner
    test_medicine_scanner("data/medicines/Citrigen/citrigen.jpeg")
