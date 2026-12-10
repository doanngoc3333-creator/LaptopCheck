import platform
import subprocess
import re
import json
print("===== Overview info =====")

print("Operating System:", platform.system())
print("OS Version:", platform.version())

print("\n===== CPU INFORMATION =====")

if platform.system() == "Windows":

    ps = (
        "Get-CimInstance Win32_Processor | "
        "Select-Object -First 1 Name, Manufacturer, "
        "NumberOfCores, NumberOfLogicalProcessors, "
        "MaxClockSpeed | ConvertTo-Json -Compress"
    )

    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", ps],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("CPU detection failed:", result.stderr)
    else:
        cpu = json.loads(result.stdout)

        print("CPU Name:", cpu["Name"])
        print("CPU Vendor:", cpu["Manufacturer"])
        print("CPU Cores:", cpu["NumberOfCores"])
        print("CPU Threads:", cpu["NumberOfLogicalProcessors"])
        print("Max Frequency:", cpu["MaxClockSpeed"], "MHz")

elif platform.system() == "Linux":

    result = subprocess.run(
        ["lscpu"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("CPU detection failed:", result.stderr)
    else:
        fields = {}

        for line in result.stdout.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                fields[key.strip()] = value.strip()

        print("CPU Name:", fields.get("Model name", "Unknown"))
        print("CPU Vendor:", fields.get("Vendor ID", "Unknown"))
        print("CPU Architecture:", fields.get("Architecture", "Unknown"))
        print("CPU Cores:", fields.get("Core(s) per socket", "Unknown"))
        print("CPU Threads:", fields.get("CPU(s)", "Unknown"))
        print("Base Frequency:", fields.get("CPU min MHz", "Unknown"), "MHz")
        print("Max Frequency:", fields.get("CPU max MHz", "Unknown"), "MHz")