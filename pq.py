import math

p = float(input("p: "))
q = float(input("q: "))

delta = ((p / 2) ** 2) - q

if delta > 0:

    sq = math.sqrt(delta)
    output_0 = (-1 * (p / 2))
    output_1 = (-1 * (p / 2)) + sq
    output_2 = (-1 * (p / 2)) - sq
    print("X = " + str(output_0) + " +- " + str(sq))
    print("X1 = " + str(output_1))
    print("X2 =  " + str(output_2))
elif delta == 0:
    sq = math.sqrt(delta)
    output = (-1 * (p / 2)) + sq
    print("X = " + str(output))
else:
    sq = math.sqrt(-1 * delta)
    output_1_1 = (-1 * (p / 2))
    output_1_2 = sq
    print("X = " + str(output_1_1) + " +- " + str(output_1_2) + "i")