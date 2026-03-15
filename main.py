from die import Die

die6 = Die()

print("Rolling 6-sided die 10 times:")
for i in range(10):
print(die6.roll_die())

die10 = Die(10)

print("\nRolling 10-sided die 10 times:")
for i in range(10):
print(die10.roll_die())

die20 = Die(20)

print("\nRolling 20-sided die 10 times:")
for i in range(10):
print(die20.roll_die())
