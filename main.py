print("Masukan subnet mask : ")


try:
    subnet = int(input())
except Exception:
    print("Input tidak valid")


hasilSubnet = [0,0,0,0,0]
count = 0
blocksize = 0
j = 7
if(subnet > 32):
    print("Input tidak valid")
else: 
    for i in range(subnet):
       hasilSubnet[count] += 2**j
       j-=1
       if(j < 0):
        j = 7
        count += 1

print("Hasil : {0}.{1}.{2}.{3}".format(hasilSubnet[0], hasilSubnet[1], hasilSubnet[2], hasilSubnet[3]))

