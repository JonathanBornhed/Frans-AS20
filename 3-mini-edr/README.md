# Mini EDR – Windows Antivirus Test

## Overview

This project is a small endpoint detection and response (EDR) exercise performed in a Windows 11 environment.

The purpose is to test Microsoft Defender Antivirus using the harmless EICAR test signature and collect security telemetry from Windows Defender's event log.

## Files

- `av-test.py` – Checks the operating system, calculates the SHA-256 hash of the EICAR test string, displays the VirusTotal search URL, creates a test file and checks whether it remains accessible.
- `get-telemetry.ps1` – Searches the Windows Defender Operational event log for detection events (Event ID 1116) and action events (Event ID 1117).

## Requirements

- Windows 10 or Windows 11
- Python 3
- PowerShell
- Microsoft Defender Antivirus

## How to Run

### 1. Run the Python test

Open PowerShell in this directory and run:

```powershell
python .\av-test.py
```

The script checks the operating system, calculates the SHA-256 hash and performs the EICAR test in a dedicated directory under the user's home folder.

### 2. Check Windows Defender telemetry

Run PowerShell with permission to execute the script, then run:

```powershell
.\get-telemetry.ps1
```

The script searches for Defender detection and action events.

## Test Results

- Operating system: Windows 11
- Antivirus: Microsoft Defender Antivirus
- Real-time protection: Enabled
- EICAR test file: Created successfully and remained readable after 10 seconds.
- Detection event (1116): Not found.
- Action event (1117): Not found.
- Test file: Manually removed after testing.

## SHA-256

`275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f`

[View hash on VirusTotal](https://www.virustotal.com/gui/search/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f)

## Conclusion

Microsoft Defender Antivirus and real-time protection were enabled during the test. However, the EICAR test file remained accessible, and no corresponding detection or action events were found in the Windows Defender Operational event log.

The test file was manually removed after the test.
