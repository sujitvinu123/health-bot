import requests

print("=== VERIFYING MEDCARE-80B WHATSAPP BOT ===")
print()

# Test 1: Flask server
try:
    response = requests.get("http://localhost:5000/")
    if response.status_code == 200 and "MedCare-80B" in response.text:
        print("✓ Flask Server: RUNNING")
    else:
        print("✗ Flask Server: NOT RESPONDING")
except:
    print("✗ Flask Server: ERROR")

# Test 2: Webhook
try:
    data = {'Body': 'test', 'From': 'whatsapp:+1234567890', 'To': 'whatsapp:+12318722913'}
    response = requests.post("http://localhost:5000/webhook", data=data)
    if response.status_code == 200 and len(response.text) > 100:
        print("✓ Webhook: WORKING")
    else:
        print("✗ Webhook: NOT WORKING PROPERLY")
except:
    print("✗ Webhook: ERROR")

# Test 3: Ngrok
try:
    response = requests.get("http://localhost:4040/api/tunnels")
    if response.status_code == 200:
        tunnels = response.json().get('tunnels', [])
        if tunnels:
            url = tunnels[0]['public_url']
            print(f"✓ Ngrok Tunnel: ACTIVE ({url})")
        else:
            print("✗ Ngrok Tunnel: NO TUNNELS")
    else:
        print("✗ Ngrok Tunnel: NOT RESPONDING")
except:
    print("✗ Ngrok Tunnel: ERROR")

# Test 4: AI Processing
try:
    from medcare import MedCare80B
    medcare = MedCare80B()
    result = medcare.process_message('headache')
    if len(result.get('response', '')) > 500:
        print("✓ MedCare-80B AI: WORKING")
    else:
        print("✗ MedCare-80B AI: RESPONSE TOO SHORT")
except:
    print("✗ MedCare-80B AI: ERROR")

print()
print("=== STATUS SUMMARY ===")
print("If all items above are ✓ (green), then:")
print("1. Your bot is working perfectly")
print("2. Just update the webhook URL in Twilio console")
print("3. Send 'hello' to WhatsApp and get instant response!")
print()
print("WEBHOOK URL TO USE IN TWILIO:")
print("https://shrieky-jimmy-unbrined.ngrok-free.dev/webhook")
