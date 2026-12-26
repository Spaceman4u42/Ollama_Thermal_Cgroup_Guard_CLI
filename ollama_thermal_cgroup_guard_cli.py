def main():
 import pathlib,subprocess
 z=[(p.parent.name,int(p.read_text())//1000) for p in pathlib.Path("/sys/class/thermal").glob("thermal_zone*/temp")]
 print({"zones_c":z,"no_turbo":pathlib.Path("/sys/devices/system/cpu/intel_pstate/no_turbo").read_text().strip()})
if __name__=="__main__": main()
