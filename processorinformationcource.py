import platform
import psutil 

print("Processor :",platform.processor())
print("Arcitecutre :", platform.machine())
print("physical cource:",psutil.cpu_count(logical=False))
print("logical cource:",psutil.cpu_count(logical=True))