import requests

# Test the webhook locally
base_url = "http://localhost:5000"

test_messages = [
    "I have headache",
    "உடல் வலி இருக்கு",
    "முடல் வலி இருக்கு",
    "मुझे सिर दर्द है",
    "Tengo dolor de cabeza",
]

for i, message in enumerate(test_messages):
    try:
        # Simulate Twilio webhook format
        data = {
            'Body': message,
            'From': '+1234567890',
            'To': '+1234567890'
        }

        print(f"\n{i+1}. Testing: '{message[:30]}...'")
        response = requests.post(f"{base_url}/webhook", data=data)

        if response.status_code == 200:
            print(f"   Status: {response.status_code}")
            print(f"   Response length: {len(response.text)} chars")
            # Print first 200 chars of response
            content = response.text[:200] + "..." if len(response.text) > 200 else response.text
            print(f"   Content: {content}")
        else:
            print(f"   Error: {response.status_code} - {response.text}")

    except Exception as e:
        print(f"   Exception: {e}")

print("\n=== Test Complete ===")
