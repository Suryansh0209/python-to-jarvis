# JARVIS - Personal Python AI Assistant (v0.1)
# Concepts: print(), variables, input(), if/else

print("===================================")
print("   JARVIS v0.1 - System Online")
print("===================================")

# 1. Variables & input() - user se naam poochna
name = input("Boss, apna naam batao: ")
print(f"\nWelcome back, {name}! Ready to build something cool today.")

# 2. User se command / choice lena
print("\nAaj kya karna hai?")
print("1. Coding seekhna")
print("2. Crypto / AI ideas explore karna")
print("3. Bas timepass")
print("4. Sci-fi 3D buildings design karna")

choice = input("\nApna choice batyie (1/2/3/4): ").strip()

# 3. if / elif / else - decision lena
if choice == "1":
    print(f"\nJarvis: Solid move, {name}! 1 line of code at a time — Jarvis v1 soon.")
elif choice == "2":
    print(f"\nJarvis: Nice, {name}! Pehle Python strong karte hain, phir AI & crypto tools banayenge.")
elif choice == "3":
    print(f"\nJarvis: Alert, {name}! Sirf 30 minute coding kar le, uske baad chill karna.")
elif choice == "4":
    print(f"\nJarvis: Excellent choice, {name}! Let's create some futuristic buildings.")
else:
    print(f"\nJarvis: Samjha nahi '{choice}', par koi na — main abhi seekh raha hoon, jaldi smart ban jaunga!")
