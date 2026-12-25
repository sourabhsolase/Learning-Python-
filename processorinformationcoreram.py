import platform
import psutil 

print("Processor :",platform.processor())
print("Arcitecutre :", platform.machine())
print("physical cource:",psutil.cpu_count(logical=False))
print("logical cource:",psutil.cpu_count(logical=True))

ram=psutil.virtual_memory()

print("Total ram:",ram.total/1024** 3,"Gb")

HDD=psutil.disk_usage("/")
print("total disk size :",HDD.total /(1024**3),"GB")
print("used disk size :",HDD.used /(1024**3),"GB")
print("free disk size :",HDD.free /(1024**3),"GB")

