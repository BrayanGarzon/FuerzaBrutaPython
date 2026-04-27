import time, sys, random, string

password = input("Password a crackear: ")
chars = string.ascii_lowercase + string.digits

print("\nINICIANDO ATAQUE DE FUERZA BRUTA...")
time.sleep(1)

for i in range(60):
    fake = "".join(random.choices(chars, k=len(password)))

    sys.stdout.write(f"\r Probando: {fake}...")
    sys.stdout.flush()
    time.sleep(0.05)

time.sleep(0.5)

print("\n\n ACCESO CONCEDIDO")
time.sleep(0.3)
print(f"🔓 CONTRASEÑA ENCONTRADA: {password}\n")