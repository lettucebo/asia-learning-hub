[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [string]$AudioFile,
    [ValidateSet('edge', 'chrome')]
    [string]$Browser = 'edge',
    [switch]$Loop,
    [string]$Url = 'https://teams.microsoft.com',
    [switch]$PrintCommandOnly,
    [switch]$PassThru
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

if (-not (Test-Path -LiteralPath $AudioFile -PathType Leaf)) {
    throw "AudioFile does not exist: $AudioFile"
}
if ([IO.Path]::GetExtension($AudioFile) -ne '.wav') {
    throw 'AudioFile must end in .wav'
}

$resolvedAudioFile = (Resolve-Path -LiteralPath $AudioFile).Path
$tempRoot = Join-Path $env:TEMP 'teams-audio-demo'
$runDirectory = Join-Path $tempRoot ([guid]::NewGuid().ToString())
$tempWav = Join-Path $runDirectory 'input.wav'
$profileDirectory = Join-Path $runDirectory 'profile'

if ($runDirectory.IndexOf(' ') -ge 0) {
    throw "Windows TEMP path must be space-free for Chromium audio capture: $runDirectory"
}

New-Item -ItemType Directory -Path $runDirectory -Force | Out-Null
Copy-Item -LiteralPath $resolvedAudioFile -Destination $tempWav
New-Item -ItemType Directory -Path $profileDirectory -Force | Out-Null

$commandName = if ($Browser -eq 'edge') { 'msedge.exe' } else { 'chrome.exe' }
$command = Get-Command $commandName -CommandType Application -ErrorAction SilentlyContinue
if ($null -ne $command) {
    $executable = $command.Source
}
else {
    $candidates = if ($Browser -eq 'edge') {
        @(
            "${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe",
            "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe"
        )
    }
    else {
        @(
            "$env:ProgramFiles\Google\Chrome\Application\chrome.exe",
            "${env:ProgramFiles(x86)}\Google\Chrome\Application\chrome.exe",
            "$env:LOCALAPPDATA\Google\Chrome\Application\chrome.exe"
        )
    }
    $executable = $candidates | Where-Object {
        $_ -and (Test-Path -LiteralPath $_ -PathType Leaf)
    } | Select-Object -First 1
}

if (-not $executable) {
    throw "Cannot resolve $Browser browser executable"
}

$captureFile = "--use-file-for-fake-audio-capture=$tempWav"
if (-not $Loop) {
    $captureFile += '%noloop'
}

$browserArguments = @(
    "--user-data-dir=$profileDirectory",
    '--no-first-run',
    '--no-default-browser-check',
    '--use-fake-device-for-media-stream',
    '--use-fake-ui-for-media-stream',
    $captureFile,
    $Url
)

if ($PrintCommandOnly) {
    Write-Output "Executable: $executable"
    Write-Output 'Arguments:'
    $browserArguments | ForEach-Object { Write-Output "  $_" }
    Write-Output "TempDirectory: $runDirectory"
    Write-Output "TempWav: $tempWav"
    Write-Output "ProfileDirectory: $profileDirectory"
    exit 0
}

$browserProcess = Start-Process -FilePath $executable -ArgumentList $browserArguments -PassThru

Write-Host '1. Keep the camera OFF.'
Write-Host '2. Join, then start Recording + Live Transcription within 30 seconds.'
Write-Host '3. Verify the opening and closing lines appear; Recap playback must last at least 5 minutes.'
Write-Host '4. Leave the meeting when the recording and transcript are saved.'

if ($PassThru) {
    $browserProcess
}
