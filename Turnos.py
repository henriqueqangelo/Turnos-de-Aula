m = "m"
v = "v"
n = "n"

turno = input("Em qual turno você estuda? ").strip().lower()

while turno != m and turno != v and turno != n:
    print("Turno Invalido! Tente novamente.")
    turno = input("Em qual turno você estuda? ").strip().lower()

if turno == m:
    print("Bom dia! ")
    
elif turno == v:
    print("Boa Tarde! ")

elif turno == n:
    print("Boa Noite! ")
    
