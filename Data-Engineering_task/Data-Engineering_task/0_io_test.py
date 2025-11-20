f= open("soton_manifest.txt",'r')
print(f.readline())
print(len(f.read().split(' ')))