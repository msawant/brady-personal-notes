# VoC & Workspace Data Fetcher for Google Workspace CLI (gws)
# Run this script in PowerShell to gather emails, meeting notes, Docs, and Sheets from the last 24 hours.

$ErrorActionPreference = "Continue"

# Locate gws executable
$gwsExe = (Get-Command gws -ErrorAction SilentlyContinue).Source
if (-not $gwsExe) {
    if (Test-Path "C:\cli_tools\gws.exe") {
        $gwsExe = "C:\cli_tools\gws.exe"
    } elseif (Test-Path "$env:APPDATA\npm\gws.cmd") {
        $gwsExe = "$env:APPDATA\npm\gws.cmd"
    } else {
        Write-Error "gws CLI not found in PATH or standard locations."
        exit 1
    }
}
Write-Host "Using gws executable: $gwsExe" -ForegroundColor Cyan

$outputDir = "G:\My Drive\Personal Notes\notes\VoC - email"
if (-not (Test-Path $outputDir)) {
    $outputDir = (Get-Location).Path
}
$outputFile = Join-Path $outputDir "workspace_raw_data.json"

# Calculate time window: last 24 hours
$now = [DateTime]::UtcNow
$cutoff = $now.AddHours(-24)
$cutoffIso = $cutoff.ToString("yyyy-MM-ddTHH:mm:ssZ")
Write-Host "Fetching items since $cutoffIso (last 24 hours)..." -ForegroundColor Yellow

$collectedData = [PSCustomObject]@{
    fetch_timestamp = $now.ToString("o")
    cutoff_timestamp = $cutoffIso
    messages = [System.Collections.Generic.List[PSObject]]::new()
    drive_files = [System.Collections.Generic.List[PSObject]]::new()
    docs = [System.Collections.Generic.List[PSObject]]::new()
    sheets = [System.Collections.Generic.List[PSObject]]::new()
}

# 1. Fetch recent Gmail messages (newer_than:2d to catch time zone edges, then filter)
Write-Host "`n[1/4] Fetching Gmail messages from last 24-48 hours..." -ForegroundColor Green
$listCmd = "& `"$gwsExe`" gmail users messages list --params '{`"userId`": `"me`", `"q`": `"newer_than:2d`", `"maxResults`": 100}'"
$listJsonRaw = Invoke-Expression $listCmd | Out-String
$listObj = $null
try {
    $listObj = $listJsonRaw | ConvertFrom-Json
} catch {
    Write-Warning "Failed to parse Gmail message list JSON."
}

$docIds = [System.Collections.Generic.HashSet[string]]::new()
$sheetIds = [System.Collections.Generic.HashSet[string]]::new()

function Extract-BodyText ($payload) {
    $text = ""
    if ($payload.body -and $payload.body.data) {
        try {
            $base64 = $payload.body.data.Replace('-', '+').Replace('_', '/')
            switch ($base64.Length % 4) {
                2 { $base64 += "==" }
                3 { $base64 += "=" }
            }
            $bytes = [System.Convert]::FromBase64String($base64)
            $text = [System.Text.Encoding]::UTF8.GetString($bytes)
        } catch {}
    }
    if ($payload.parts) {
        foreach ($part in $payload.parts) {
            if ($part.mimeType -eq "text/plain" -and $part.body -and $part.body.data) {
                try {
                    $base64 = $part.body.data.Replace('-', '+').Replace('_', '/')
                    switch ($base64.Length % 4) {
                        2 { $base64 += "==" }
                        3 { $base64 += "=" }
                    }
                    $bytes = [System.Convert]::FromBase64String($base64)
                    $text += "`n" + [System.Text.Encoding]::UTF8.GetString($bytes)
                } catch {}
            } elseif ($part.parts) {
                $text += "`n" + (Extract-BodyText $part)
            }
        }
    }
    return $text
}

if ($listObj -and $listObj.messages) {
    Write-Host "Found $($listObj.messages.Count) messages in range. Inspecting details..." -ForegroundColor Gray
    $count = 0
    foreach ($m in $listObj.messages) {
        $count++
        Write-Host "  ($count/$($listObj.messages.Count)) Fetching message $($m.id)..." -NoNewline
        $getCmd = "& `"$gwsExe`" gmail users messages get --params '{`"userId`": `"me`", `"id`": `"$($m.id)`", `"format`": `"full`"}'"
        $msgJson = Invoke-Expression $getCmd | Out-String
        try {
            $msgObj = $msgJson | ConvertFrom-Json
            if ($msgObj -and $msgObj.id) {
                # Check internalDate (epoch ms)
                $epochMs = [int64]$msgObj.internalDate
                $msgDate = [DateTimeOffset]::FromUnixTimeMilliseconds($epochMs).UtcDateTime
                
                # Filter to last 24h (with 1-hour grace window: 25h)
                if ($msgDate -ge $now.AddHours(-25)) {
                    $headers = @{}
                    if ($msgObj.payload.headers) {
                        foreach ($h in $msgObj.payload.headers) {
                            $headers[$h.name.ToLower()] = $h.value
                        }
                    }

                    $bodyText = Extract-BodyText $msgObj.payload
                    $fullContent = ($msgObj.snippet + "`n" + $bodyText)

                    # Scan for Google Docs links
                    $docMatches = [regex]::Matches($fullContent, "docs\.google\.com/document/d/([a-zA-Z0-9_-]{20,})")
                    foreach ($match in $docMatches) {
                        $docIds.Add($match.Groups[1].Value) | Out-Null
                    }

                    # Scan for Google Sheets links
                    $sheetMatches = [regex]::Matches($fullContent, "docs\.google\.com/spreadsheets/d/([a-zA-Z0-9_-]{20,})")
                    foreach ($match in $sheetMatches) {
                        $sheetIds.Add($match.Groups[1].Value) | Out-Null
                    }

                    $msgItem = [PSCustomObject]@{
                        id = $msgObj.id
                        threadId = $msgObj.threadId
                        subject = $headers["subject"]
                        from = $headers["from"]
                        to = $headers["to"]
                        date = $headers["date"]
                        utc_date = $msgDate.ToString("o")
                        snippet = $msgObj.snippet
                        body = $bodyText
                        labels = $msgObj.labelIds
                    }
                    $collectedData.messages.Add($msgItem)
                    Write-Host " OK ($($headers["subject"]))" -ForegroundColor Green
                } else {
                    Write-Host " Skipped (Older than 25h: $($msgDate.ToString("yyyy-MM-dd HH:mm")))" -ForegroundColor DarkGray
                }
            }
        } catch {
            Write-Host " Error parsing message $($m.id)" -ForegroundColor Red
        }
    }
}

# 2. Query Google Drive for files modified or created in last 24 hours (transcripts, meeting notes, docs)
Write-Host "`n[2/4] Querying Google Drive for recently modified files, meeting notes & transcripts..." -ForegroundColor Green
$driveQuery = "modifiedTime > '$cutoffIso' or createdTime > '$cutoffIso'"
$driveCmd = "& `"$gwsExe`" drive files list --params '{`"q`": `"modifiedTime > \`"$cutoffIso\`"`", `"pageSize`": 50, `"fields`": `"files(id, name, mimeType, description, webViewLink, modifiedTime, createdTime)`"}'"
$driveJsonRaw = Invoke-Expression $driveCmd | Out-String
try {
    $driveObj = $driveJsonRaw | ConvertFrom-Json
    if ($driveObj -and $driveObj.files) {
        foreach ($file in $driveObj.files) {
            $collectedData.drive_files.Add($file)
            Write-Host "  Found Drive file: $($file.name) ($($file.mimeType))" -ForegroundColor Cyan
            if ($file.mimeType -eq "application/vnd.google-apps.document") {
                $docIds.Add($file.id) | Out-Null
            } elseif ($file.mimeType -eq "application/vnd.google-apps.spreadsheet") {
                $sheetIds.Add($file.id) | Out-Null
            }
        }
    }
} catch {
    Write-Warning "Could not list Drive files: $_"
}

# 3. Inspect Linked Google Docs & Meeting Transcripts
Write-Host "`n[3/4] Inspecting Google Docs & Meeting Transcripts ($($docIds.Count) detected)..." -ForegroundColor Green
function Extract-DocText ($docObj) {
    $text = [System.Text.StringBuilder]::new()
    if ($docObj.body -and $docObj.body.content) {
        foreach ($elem in $docObj.body.content) {
            if ($elem.paragraph -and $elem.paragraph.elements) {
                foreach ($pElem in $elem.paragraph.elements) {
                    if ($pElem.textRun -and $pElem.textRun.content) {
                        $text.Append($pElem.textRun.content) | Out-Null
                    }
                }
            }
        }
    }
    return $text.ToString()
}

foreach ($dId in $docIds) {
    Write-Host "  Fetching Doc $dId..." -NoNewline
    $docCmd = "& `"$gwsExe`" docs documents get --params '{`"documentId`": `"$dId`"}'"
    $docJson = Invoke-Expression $docCmd | Out-String
    try {
        $docObj = $docJson | ConvertFrom-Json
        if ($docObj -and $docObj.title) {
            $docContent = Extract-DocText $docObj
            $docRecord = [PSCustomObject]@{
                id = $dId
                title = $docObj.title
                text = $docContent
            }
            $collectedData.docs.Add($docRecord)
            Write-Host " OK ($($docObj.title))" -ForegroundColor Green
        } else {
            Write-Host " Inaccessible or empty." -ForegroundColor Yellow
        }
    } catch {
        Write-Host " Failed to retrieve." -ForegroundColor DarkYellow
    }
}

# 4. Inspect Linked Google Sheets
Write-Host "`n[4/4] Inspecting Google Sheets ($($sheetIds.Count) detected)..." -ForegroundColor Green
foreach ($sId in $sheetIds) {
    Write-Host "  Fetching Sheet $sId..." -NoNewline
    $sheetCmd = "& `"$gwsExe`" sheets spreadsheets get --params '{`"spreadsheetId`": `"$sId`"}'"
    $sheetJson = Invoke-Expression $sheetCmd | Out-String
    try {
        $sheetObj = $sheetJson | ConvertFrom-Json
        if ($sheetObj -and $sheetObj.properties) {
            $sheetNames = @()
            if ($sheetObj.sheets) {
                $sheetNames = $sheetObj.sheets | ForEach-Object { $_.properties.title }
            }
            $sheetRecord = [PSCustomObject]@{
                id = $sId
                title = $sheetObj.properties.title
                sheetNames = $sheetNames
            }
            $collectedData.sheets.Add($sheetRecord)
            Write-Host " OK ($($sheetObj.properties.title))" -ForegroundColor Green
        } else {
            Write-Host " Inaccessible or empty." -ForegroundColor Yellow
        }
    } catch {
        Write-Host " Failed to retrieve." -ForegroundColor DarkYellow
    }
}

# Save raw output
Write-Host "`nSaving combined dataset to $outputFile..." -ForegroundColor Green
$collectedData | ConvertTo-Json -Depth 10 | Set-Content -Path $outputFile -Encoding UTF8
Write-Host "DONE! Fetched $($collectedData.messages.Count) messages, $($collectedData.drive_files.Count) Drive files, $($collectedData.docs.Count) Docs, and $($collectedData.sheets.Count) Sheets." -ForegroundColor Cyan
