
def min(x, y):
    if x < y:
        return x
    else:
        return y

drop = 0
count = 0

cap = int(input("Enter the bucket size:\n"))
process = int(input("Enter the processing rate:\n"))
nsec = int(input("Enter the number of seconds you want to simulate:\n"))

inp = []

for i in range(nsec):
    packet = int(input(f"Enter the size of the packet entering at {i+1} sec:\n"))
    inp.append(packet)

print("\nSecond | Packet Received | Packet Sent | Packet Left | Dropped")

for i in range(nsec):
    count += inp[i]

    if count > cap:
        drop = count - cap
        count = cap

    print(f"{i+1}\t {inp[i]}\t\t", end="")

    mini = min(count, process)
    print(f"{mini}\t\t", end="")

    count = count - mini

    print(f"{count}\t\t {drop}")

    drop = 0

while count != 0:
    if count > cap:
        drop = count - cap
        count = cap

    print(f"{i+2}\t 0\t\t", end="")

    mini = min(count, process)
    print(f"{mini}\t\t", end="")

    count = count - mini

    print(f"{count}\t\t {drop}")

    drop = 0
    i += 1
