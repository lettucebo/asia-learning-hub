import asyncio
import json
import os
import re
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path

import pytest


AUDIO_DIR = Path(__file__).resolve().parents[1]
SCRIPT_PATH = AUDIO_DIR / "generate_meeting_audio.py"
POWERSHELL_PATH = AUDIO_DIR / "Start-TeamsAudioWindow.ps1"
SCRIPT_JSON_PATH = AUDIO_DIR / "meeting-script.json"
sys.path.insert(0, str(AUDIO_DIR))

import generate_meeting_audio as generator  # noqa: E402


def write_silent_wav(path: Path, seconds: float = 0.1) -> None:
    sample_rate = 24_000
    frames = int(sample_rate * seconds)
    with wave.open(str(path), "wb") as audio:
        audio.setnchannels(1)
        audio.setsampwidth(2)
        audio.setframerate(sample_rate)
        audio.writeframes(b"\0\0" * frames)


async def fake_tts(turn: dict, destination: Path) -> None:
    assert turn["text"]
    write_silent_wav(destination, 0.12)


def test_meeting_script_schema_roles_and_ground_truth() -> None:
    document = json.loads(SCRIPT_JSON_PATH.read_text(encoding="utf-8"))
    generator.validate_script(document)

    assert document["schema_version"] == 1
    assert document["default_provider"] == "edge-tts"
    assert document["tracks"]["recap_full"]["min_spoken_seconds"] >= 300
    assert {
        track["output_stem"] for track in document["tracks"].values()
    } == {"live-90s", "recap-5m30s"}

    all_turns = [
        turn
        for track in document["tracks"].values()
        for turn in track["turns"]
    ]
    assert {turn["role"] for turn in all_turns} == {
        "Credit Chair",
        "Credit Lead",
        "Financial Controller",
        "Procurement Review",
        "IT Controls Lead",
    }
    assert all(turn["voice"].startswith(("en-US-", "en-SG-")) for turn in all_turns)
    assert all(turn["voice"].endswith("Neural") for turn in all_turns)

    live_text = "\n".join(
        turn["text"] for turn in document["tracks"]["live_90s"]["turns"]
    )
    live_required_tokens = (
        "Meridian Retail Group Pte. Ltd.",
        "18 Dec 2026",
        "SGD 25.0M Revolving Working Capital Facility",
        "not cleared or approved",
        "SGD 17.8M",
        "conditional 60-day SGD 18.0M bridge",
        "SGD 0.2M",
        "SGD 7.0M",
        "I own ER-01 and will provide reversal and cut-off evidence",
        "ER-01, PCJ-2612-01 SGD 1,250,000, is Open",
        "Lidia Holloway owns reversal and cut-off evidence",
        "Email 17 Dec 2026 17:00 SGT",
        "SharePoint tracker 18 Dec 2026 12:00 SGT",
        "I, Lee Gu, arbitrate and record the reconciled ER-01 deadline",
        "ER-03, PCJ-2612-04 SGD 99,900, is Open",
        "due 17 Dec 2026 17:00 SGT",
        "board disclosure and rate benchmark",
        "ER-02 PCJ-2612-02 SGD 450,000 V0006 OldTech is Partial",
        "Isaiah Langer, Procurement Review",
        "due 17 Dec 2026 15:00 SGT",
        "verbal assurance is unverified",
        "GRN and reactivation chain",
        "ER-04 Blocked, Unassigned",
        "due 18 Dec 2026 09:00 SGT",
        "SGD 6.4M haircuts",
        "assign an owner for ageing and signed MY & TH count sheets",
        "ER-05 PCJ-2612-03A/B SGD 200,000 V0007 Harbour Legal",
        "Open, Unassigned, due TBD",
        "assign an owner for invoices, scope and approvals",
        "ER-06 is Partial",
        "Diego Siciliani, IT Controls Lead",
        "due 17 Dec 2026 12:00 SGT",
        "delayed-revocation and FIN_POST_SG02",
        "named-operator evidence and the remediation boundary",
    )
    recap_text = "\n".join(
        turn["text"] for turn in document["tracks"]["recap_full"]["turns"]
    )
    recap_required_tokens = (
        "Meridian Retail Group Pte. Ltd.",
        "18 Dec 2026",
        "SGD 25.0M Revolving Working Capital Facility",
        "SGD 144.6M",
        "+19.4",
        "SGD 5.1M",
        "-27.8",
        "SGD 28.9M",
        "+41.2",
        "SGD 13.5M",
        "+64.3",
        "3.2 times to 2.4 times",
        "2.75 times soft trigger",
        "1.31 times to 1.19 times",
        "1.25 times minimum",
        "58 to 63 days",
        "60-day maximum",
        "SGD 2,074,750",
        "PCJ-2612-01",
        "SGD 1,250,000",
        "ER-01 is Open",
        "Lidia owns the reversal and cut-off evidence and will provide it",
        "I, Lee Gu, arbitrate and record the reconciled ER-01 deadline",
        "17 Dec 2026 17:00 SGT",
        "18 Dec 2026 12:00 SGT",
        "PCJ-2612-02",
        "SGD 450,000",
        "V0006 OldTech",
        "ER-02 is Partial",
        "Isaiah Langer",
        "17 Dec 2026 15:00 SGT",
        "PCJ-2612-03A/B",
        "SGD 200,000",
        "V0007 Harbour Legal",
        "ER-05 is Open",
        "Unassigned",
        "TBD",
        "PCJ-2612-04",
        "SGD 99,900",
        "ER-03 is Open",
        "PCJ-2612-05A-C",
        "SGD 74,850",
        "V0001 Pacific Freight",
        "ER-04 is Blocked",
        "18 Dec 2026 09:00 SGT",
        "SGD 6.4M",
        "signed MY & TH count sheets",
        "ER-06 is Partial",
        "Diego Siciliani",
        "17 Dec 2026 12:00 SGT",
        "FIN_POST_SG02",
        "SGD 17.8M",
        "conditional 60-day SGD 18.0M bridge",
        "SGD 0.2M",
        "SGD 7.0M",
    )

    forbidden = (
        "bridge is approved",
        "bridge is ready",
        "bridge has been approved",
        "full renewal is approved",
        "renewal has been approved",
        "full sgd 25.0m renewal is cleared",
    )

    for track_name, text, required_tokens in (
        ("live_90s", live_text, live_required_tokens),
        ("recap_full", recap_text, recap_required_tokens),
    ):
        missing = [token for token in required_tokens if token not in text]
        assert not missing, f"{track_name} missing Ground Truth tokens: {missing}"
        lowered = text.lower()
        assert not any(phrase in lowered for phrase in forbidden), track_name

        lee_text = "\n".join(
            turn["text"]
            for turn in document["tracks"][track_name]["turns"]
            if turn["speaker"] == "Lee Gu"
        )
        lidia_text = "\n".join(
            turn["text"]
            for turn in document["tracks"][track_name]["turns"]
            if turn["speaker"] == "Lidia Holloway"
        )
        assert (
            "I, Lee Gu, arbitrate and record the reconciled ER-01 deadline"
            in lee_text
        ), track_name
        assert "reconcil" not in lidia_text.lower(), track_name
        assert "arbitrat" not in lidia_text.lower(), track_name

    assert "Meeting opening cue." in recap_text
    assert "Meeting closing cue." in recap_text


def test_render_track_with_mocked_tts_and_real_ffmpeg(tmp_path: Path) -> None:
    source = generator.load_script()
    track = source["tracks"]["live_90s"]
    test_track = {
        **track,
        "output_stem": "mock-render",
        "min_spoken_seconds": 1.0,
        "turns": [
            {**track["turns"][0], "pause_after_ms": 100},
            {**track["turns"][1], "pause_after_ms": 100},
        ],
    }

    mp3_path, wav_path = asyncio.run(
        generator.render_track(
            "mock-render",
            test_track,
            "edge-tts",
            output_dir=tmp_path,
            lead_in_seconds=2.0,
            synthesizer=fake_tts,
        )
    )

    assert mp3_path.is_file()
    assert wav_path.is_file()
    assert generator.measure_mp3_seconds(mp3_path) >= 1.0
    with wave.open(str(wav_path), "rb") as audio:
        assert audio.getframerate() == 48_000
        assert audio.getnchannels() == 1
        assert audio.getsampwidth() == 2
        silence = audio.readframes(int(audio.getframerate() * 2))
        assert not any(silence), "the WAV lead-in must be silent"


def test_render_track_rejects_duration_below_minimum(tmp_path: Path) -> None:
    source = generator.load_script()
    track = {
        **source["tracks"]["live_90s"],
        "output_stem": "too-short",
        "min_spoken_seconds": 5.0,
        "turns": [{**source["tracks"]["live_90s"]["turns"][0], "pause_after_ms": 0}],
    }

    existing_mp3 = tmp_path / "too-short.mp3"
    existing_wav = tmp_path / "too-short.wav"
    existing_mp3.write_bytes(b"existing good mp3")
    existing_wav.write_bytes(b"existing good wav")

    with pytest.raises(RuntimeError, match="below min_spoken_seconds"):
        asyncio.run(
            generator.render_track(
                "too-short",
                track,
                "edge-tts",
                output_dir=tmp_path,
                lead_in_seconds=0,
                synthesizer=fake_tts,
            )
        )
    assert existing_mp3.read_bytes() == b"existing good mp3"
    assert existing_wav.read_bytes() == b"existing good wav"


def test_powershell_ast_syntax() -> None:
    powershell = shutil.which("pwsh") or shutil.which("powershell")
    if not powershell:
        pytest.skip("PowerShell is unavailable")
    escaped = str(POWERSHELL_PATH).replace("'", "''")
    command = (
        "$tokens=$null; $errors=$null; "
        f"[System.Management.Automation.Language.Parser]::ParseFile('{escaped}', "
        "[ref]$tokens, [ref]$errors) | Out-Null; "
        "if ($errors.Count) { $errors | ForEach-Object { Write-Error $_ }; exit 1 }"
    )
    result = subprocess.run(
        [powershell, "-NoProfile", "-NonInteractive", "-Command", command],
        check=False,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr


def parse_print_only_output(output: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line in output.splitlines():
        if line.startswith(("TempDirectory: ", "TempWav: ", "ProfileDirectory: ")):
            key, value = line.split(": ", 1)
            values[key] = value
    return values


def test_powershell_print_only_copies_space_path_and_builds_flags() -> None:
    powershell = shutil.which("pwsh") or shutil.which("powershell")
    if not powershell:
        pytest.skip("PowerShell is unavailable")
    source_wav = AUDIO_DIR / ".space source.wav"
    write_silent_wav(source_wav)
    created_directories: list[Path] = []
    try:
        result = subprocess.run(
            [
                powershell,
                "-NoProfile",
                "-NonInteractive",
                "-File",
                str(POWERSHELL_PATH),
                "-AudioFile",
                str(source_wav),
                "-PrintCommandOnly",
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0, result.stderr
        paths = parse_print_only_output(result.stdout)
        run_directory = Path(paths["TempDirectory"])
        temp_wav = Path(paths["TempWav"])
        profile = Path(paths["ProfileDirectory"])
        created_directories.append(run_directory)

        assert " " in str(source_wav)
        assert " " not in str(run_directory)
        assert run_directory.parent.name == "teams-audio-demo"
        assert temp_wav.name == "input.wav"
        assert profile.name == "profile"
        assert temp_wav.read_bytes() == source_wav.read_bytes()
        assert f"--user-data-dir={profile}" in result.stdout
        assert "--use-fake-device-for-media-stream" in result.stdout
        assert "--use-fake-ui-for-media-stream" in result.stdout
        assert f"--use-file-for-fake-audio-capture={temp_wav}%noloop" in result.stdout
        assert "https://teams.microsoft.com" in result.stdout

        loop_result = subprocess.run(
            [
                powershell,
                "-NoProfile",
                "-NonInteractive",
                "-File",
                str(POWERSHELL_PATH),
                "-AudioFile",
                str(source_wav),
                "-Loop",
                "-PrintCommandOnly",
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        assert loop_result.returncode == 0, loop_result.stderr
        loop_paths = parse_print_only_output(loop_result.stdout)
        created_directories.append(Path(loop_paths["TempDirectory"]))
        assert "%noloop" not in loop_result.stdout
        assert (
            f"--use-file-for-fake-audio-capture={loop_paths['TempWav']}"
            in loop_result.stdout
        )
    finally:
        source_wav.unlink(missing_ok=True)
        for directory in created_directories:
            shutil.rmtree(directory, ignore_errors=True)


@pytest.mark.skipif(os.name != "nt", reason="requires Windows Edge")
def test_msedge_launch_command_uses_temporary_audio_paths() -> None:
    powershell = shutil.which("pwsh") or shutil.which("powershell")
    edge = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
    if not powershell or not edge.is_file():
        pytest.skip("PowerShell and Microsoft Edge are required")

    source_wav = AUDIO_DIR / ".edge launch source.wav"
    write_silent_wav(source_wav, 1.0)
    process_id: int | None = None
    run_directory: Path | None = None
    script = str(POWERSHELL_PATH).replace("'", "''")
    audio = str(source_wav).replace("'", "''")
    wrapper = f"""
$process = & '{script}' -AudioFile '{audio}' -Url 'about:blank' -PassThru
$commandLine = $null
for ($attempt = 0; $attempt -lt 30; $attempt++) {{
    $item = Get-CimInstance Win32_Process -Filter "ProcessId = $($process.Id)" -ErrorAction SilentlyContinue
    if ($item) {{ $commandLine = $item.CommandLine; break }}
    Start-Sleep -Milliseconds 100
}}
[pscustomobject]@{{ Pid = $process.Id; CommandLine = $commandLine }} |
    ConvertTo-Json -Compress | ForEach-Object {{ "RESULT=$_"; }}
"""

    try:
        result = subprocess.run(
            [powershell, "-NoProfile", "-NonInteractive", "-Command", wrapper],
            check=False,
            capture_output=True,
            text=True,
            timeout=30,
        )
        assert result.returncode == 0, result.stderr
        result_line = next(
            line.removeprefix("RESULT=")
            for line in result.stdout.splitlines()
            if line.startswith("RESULT=")
        )
        payload = json.loads(result_line)
        process_id = int(payload["Pid"])
        command_line = payload["CommandLine"]
        assert command_line, "Win32_Process did not expose the launched Edge command line"

        user_data_match = re.search(r"--user-data-dir=([^\s\"]+)", command_line)
        capture_match = re.search(
            r"--use-file-for-fake-audio-capture=([^\s\"]+input\.wav)%noloop",
            command_line,
        )
        assert user_data_match
        assert capture_match
        profile = Path(user_data_match.group(1))
        temp_wav = Path(capture_match.group(1))
        run_directory = profile.parent
        assert " " not in str(run_directory)
        assert profile.name == "profile"
        assert temp_wav.name == "input.wav"
        assert temp_wav.parent == run_directory
        assert temp_wav.read_bytes() == source_wav.read_bytes()
        assert "about:blank" in command_line
    finally:
        if process_id is not None:
            subprocess.run(
                [
                    powershell,
                    "-NoProfile",
                    "-NonInteractive",
                    "-Command",
                    f"Stop-Process -Id {process_id} -ErrorAction SilentlyContinue",
                ],
                check=False,
                capture_output=True,
                text=True,
                timeout=20,
            )
        for _ in range(20):
            if run_directory is None or not run_directory.exists():
                break
            try:
                shutil.rmtree(run_directory)
                break
            except OSError:
                time.sleep(0.25)
        source_wav.unlink(missing_ok=True)
