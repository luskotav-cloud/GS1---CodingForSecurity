import subprocess

site = input("Digite o site: ")
resultado = subprocess.run(['ping', '-n', '1', site], capture_output=True, text=True)

resultado.returncode == 0 and 'TTL=' in resultado.stdout

print(f"{site} respondeu.")

for line in resultado.stdout.splitlines():
    ip = line.split()[2].strip(':')
    print(f"IP: {ip}")
    ttl = line.split('TTL=')[1].split()[0]
    print(f"TTL: {ttl}")
