
# Get Windows Defender telemetry

$LogName = 'Microsoft-Windows-Windows Defender/Operational'

Write-Host "=== Windows Defender Telemetry ==="

try {
    $Events = Get-WinEvent -FilterHashtable @{
        LogName = $LogName
        Id = 1116, 1117
    } -MaxEvents 20 -ErrorAction Stop

    Write-Host "[+] Found $($Events.Count) detection/action event(s)."

    $Events | Format-List TimeCreated, Id, Message
}
catch {
    if ($_.FullyQualifiedErrorId -like '*NoMatchingEventsFound*') {
        Write-Host "[+] No detection or action events found."
    }
    else {
        Write-Host "[!] Failed to read Windows Defender event log: $($_.Exception.Message)"
        exit 1
    }
}
