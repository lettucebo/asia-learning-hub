#!/usr/bin/env python3
"""Generate meeting-audio tracks from meeting-script.json."""

from __future__ import annotations

import argparse
import asyncio
import json
import re
import shutil
import subprocess
import tempfile
import wave
from pathlib import Path
from typing import Any, Awaitable, Callable


SCRIPT_DIR = Path(__file__).resolve().parent
SCRIPT_PATH = SCRIPT_DIR / "meeting-script.json"
OUTPUT_DIR = SCRIPT_DIR / "output"
REQUIRED_TRACKS = ("live_90s", "recap_full")
ROLE_BY_SPEAKER = {
    "Patti Fernandez": "Credit Chair",
    "Lee Gu": "Credit Lead",
    "Lidia Holloway": "Financial Controller",
    "Isaiah Langer": "Procurement Review",
    "Diego Siciliani": "IT Controls Lead",
}
VOICE_PATTERN = re.compile(r"^en-(?:US|SG)-[A-Za-z0-9]+Neural$")
Synthesizer = Callable[[dict[str, Any], Path], Awaitable[None]]


def load_script(path: Path = SCRIPT_PATH) -> dict[str, Any]:
    """Load and validate the meeting script."""
    try:
        with path.open("r", encoding="utf-8") as handle:
            document = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read {path}: {exc}") from exc

    validate_script(document)
    return document


def validate_script(document: dict[str, Any]) -> None:
    """Validate fields needed by rendering without imposing a provider SDK."""
    if not isinstance(document, dict):
        raise ValueError("meeting-script.json must contain a JSON object")
    if document.get("schema_version") != 1:
        raise ValueError("schema_version must be 1")
    if document.get("default_provider") != "edge-tts":
        raise ValueError("default_provider must be 'edge-tts'")

    tracks = document.get("tracks")
    if not isinstance(tracks, dict):
        raise ValueError("tracks must be an object")
    for track_name in REQUIRED_TRACKS:
        if track_name not in tracks:
            raise ValueError(f"tracks is missing {track_name!r}")

    seen_stems: set[str] = set()
    for track_name, track in tracks.items():
        if not isinstance(track, dict):
            raise ValueError(f"track {track_name!r} must be an object")
        for key in ("output_stem", "target_duration_seconds", "min_spoken_seconds", "turns"):
            if key not in track:
                raise ValueError(f"track {track_name!r} is missing {key!r}")

        stem = track["output_stem"]
        if not isinstance(stem, str) or not stem or Path(stem).name != stem:
            raise ValueError(f"track {track_name!r} has an invalid output_stem")
        if stem in seen_stems:
            raise ValueError(f"duplicate output_stem {stem!r}")
        seen_stems.add(stem)

        target = track["target_duration_seconds"]
        minimum = track["min_spoken_seconds"]
        if not isinstance(target, (int, float)) or target <= 0:
            raise ValueError(f"track {track_name!r} target_duration_seconds must be positive")
        if not isinstance(minimum, (int, float)) or minimum <= 0:
            raise ValueError(f"track {track_name!r} min_spoken_seconds must be positive")

        turns = track["turns"]
        if not isinstance(turns, list) or not turns:
            raise ValueError(f"track {track_name!r} turns must be a non-empty array")
        for index, turn in enumerate(turns, start=1):
            label = f"track {track_name!r} turn {index}"
            if not isinstance(turn, dict):
                raise ValueError(f"{label} must be an object")
            required = {"speaker", "role", "voice", "text", "pause_after_ms"}
            missing = sorted(required - turn.keys())
            if missing:
                raise ValueError(f"{label} is missing {', '.join(missing)}")

            speaker = turn["speaker"]
            if speaker not in ROLE_BY_SPEAKER:
                raise ValueError(f"{label} has an unknown speaker {speaker!r}")
            if turn["role"] != ROLE_BY_SPEAKER[speaker]:
                raise ValueError(
                    f"{label} role for {speaker} must be {ROLE_BY_SPEAKER[speaker]!r}"
                )
            if not isinstance(turn["voice"], str) or not VOICE_PATTERN.fullmatch(turn["voice"]):
                raise ValueError(f"{label} must use an en-US or en-SG Edge neural voice")
            if not isinstance(turn["text"], str) or not turn["text"].strip():
                raise ValueError(f"{label} text must be a non-empty string")
            pause = turn["pause_after_ms"]
            if isinstance(pause, bool) or not isinstance(pause, int) or pause < 0:
                raise ValueError(f"{label} pause_after_ms must be a non-negative integer")


async def synthesize_edge_tts(
    turn: dict[str, Any], destination: Path, speech_rate: str = "+15%"
) -> None:
    """Synthesize one turn with Edge TTS."""
    try:
        import edge_tts
    except ImportError as exc:
        raise RuntimeError("edge-tts is required to render audio") from exc

    await edge_tts.Communicate(
        turn["text"], turn["voice"], rate=speech_rate
    ).save(str(destination))


async def synthesize_turn(
    turn: dict[str, Any],
    destination: Path,
    provider: str,
    speech_rate: str = "+15%",
    synthesizer: Synthesizer | None = None,
) -> None:
    """Dispatch one turn without coupling ffmpeg assembly to a TTS provider."""
    if provider == "edge-tts":
        if synthesizer:
            await synthesizer(turn, destination)
        else:
            await synthesize_edge_tts(turn, destination, speech_rate)
        return

    # Microsoft Foundry / MAI-Voice can be added as a provider here later.
    raise ValueError(f"Unsupported TTS provider: {provider}")


def estimate_track_seconds(track: dict[str, Any], words_per_minute: int = 112) -> float:
    """Estimate speech plus configured pauses and the MP3's one-second lead pause."""
    words = sum(len(turn["text"].split()) for turn in track["turns"])
    pause_seconds = sum(turn["pause_after_ms"] for turn in track["turns"]) / 1000
    return 1.0 + (words / words_per_minute * 60) + pause_seconds


def run_process(command: list[str], *, cwd: Path | None = None) -> None:
    try:
        subprocess.run(
            command,
            cwd=cwd,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
    except FileNotFoundError as exc:
        raise RuntimeError(f"Required executable was not found: {command[0]}") from exc
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or exc.stdout or "").strip()
        raise RuntimeError(f"{command[0]} failed: {detail}") from exc


def create_silence(path: Path, seconds: float) -> None:
    run_process(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=channel_layout=mono:sample_rate=48000",
            "-t",
            f"{seconds:.6f}",
            "-ar",
            "48000",
            "-ac",
            "1",
            "-c:a",
            "pcm_s16le",
            str(path),
        ]
    )


def convert_turn(source: Path, destination: Path, pause_seconds: float) -> None:
    run_process(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(source),
            "-af",
            f"aresample=48000,apad=pad_dur={pause_seconds:.6f}",
            "-ar",
            "48000",
            "-ac",
            "1",
            "-c:a",
            "pcm_s16le",
            str(destination),
        ]
    )


def concatenate_wavs(paths: list[Path], destination: Path, work_dir: Path) -> None:
    list_path = work_dir / f"{destination.stem}-concat.txt"
    list_path.write_text(
        "".join(f"file '{path.name}'\n" for path in paths),
        encoding="utf-8",
    )
    run_process(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            list_path.name,
            "-c",
            "copy",
            str(destination),
        ],
        cwd=work_dir,
    )


def encode_mp3(source: Path, destination: Path) -> None:
    run_process(
        [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(source),
            "-ar",
            "48000",
            "-ac",
            "1",
            "-c:a",
            "libmp3lame",
            "-q:a",
            "3",
            str(destination),
        ]
    )


def measure_wav_seconds(path: Path) -> float:
    with wave.open(str(path), "rb") as audio:
        return audio.getnframes() / audio.getframerate()


def wav_properties(path: Path) -> tuple[int, int, int]:
    with wave.open(str(path), "rb") as audio:
        return audio.getframerate(), audio.getnchannels(), audio.getsampwidth() * 8


def measure_mp3_seconds(path: Path) -> float:
    result = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    return float(result.stdout.strip())


async def render_track(
    track_name: str,
    track: dict[str, Any],
    provider: str,
    *,
    output_dir: Path = OUTPUT_DIR,
    lead_in_seconds: float = 30.0,
    synthesizer: Synthesizer | None = None,
) -> tuple[Path, Path]:
    """Render one track and enforce its minimum MP3 duration."""
    if lead_in_seconds < 0:
        raise ValueError("lead_in_seconds cannot be negative")
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = track["output_stem"]
    speech_rate = "+62%" if track_name == "live_90s" else "+15%"
    mp3_path = output_dir / f"{stem}.mp3"
    wav_path = output_dir / f"{stem}.wav"

    with tempfile.TemporaryDirectory(prefix=f".{stem}-", dir=output_dir) as temp_name:
        work_dir = Path(temp_name)
        staged_mp3_path = work_dir / f"{stem}.mp3"
        staged_wav_path = work_dir / f"{stem}.wav"
        create_silence(work_dir / "start.wav", 1.0)
        segments = [work_dir / "start.wav"]

        for index, turn in enumerate(track["turns"], start=1):
            encoded_turn = work_dir / f"turn-{index:03d}.mp3"
            wav_turn = work_dir / f"turn-{index:03d}.wav"
            await synthesize_turn(
                turn,
                encoded_turn,
                provider,
                speech_rate,
                synthesizer,
            )
            convert_turn(encoded_turn, wav_turn, turn["pause_after_ms"] / 1000)
            segments.append(wav_turn)

        master_path = work_dir / "master.wav"
        concatenate_wavs(segments, master_path, work_dir)
        encode_mp3(master_path, staged_mp3_path)

        if lead_in_seconds:
            lead_in_path = work_dir / "lead-in.wav"
            create_silence(lead_in_path, lead_in_seconds)
            concatenate_wavs(
                [lead_in_path, master_path], staged_wav_path, work_dir
            )
        else:
            shutil.copyfile(master_path, staged_wav_path)

        wav_duration = measure_wav_seconds(staged_wav_path)
        mp3_duration = measure_mp3_seconds(staged_mp3_path)
        sample_rate, channels, bits = wav_properties(staged_wav_path)
        minimum = float(track["min_spoken_seconds"])
        if mp3_duration < minimum:
            raise RuntimeError(
                f"{track_name}: MP3 duration {mp3_duration:.3f}s is below "
                f"min_spoken_seconds {minimum:.3f}s"
            )

        shutil.copyfile(staged_mp3_path, mp3_path)
        shutil.copyfile(staged_wav_path, wav_path)

    print(
        f"{track_name}: MP3 {mp3_duration:.3f}s; "
        f"WAV {wav_duration:.3f}s ({sample_rate} Hz, {channels} channel, "
        f"{bits}-bit PCM, {lead_in_seconds:g}s lead-in)"
    )
    return mp3_path, wav_path


def selected_tracks(document: dict[str, Any], selection: str) -> list[tuple[str, dict[str, Any]]]:
    tracks = document["tracks"]
    if selection == "live":
        return [("live_90s", tracks["live_90s"])]
    if selection == "recap":
        return [("recap_full", tracks["recap_full"])]
    return [("live_90s", tracks["live_90s"]), ("recap_full", tracks["recap_full"])]


async def run(arguments: argparse.Namespace) -> int:
    document = load_script()
    chosen = selected_tracks(document, arguments.only)

    if arguments.dry_run:
        for name, track in chosen:
            words_per_minute = 150 if name == "live_90s" else 112
            estimate = estimate_track_seconds(track, words_per_minute)
            print(
                f"{name}: estimated MP3 {estimate:.1f}s; "
                f"target {track['target_duration_seconds']}s; "
                f"minimum {track['min_spoken_seconds']}s"
            )
        return 0

    provider = document["default_provider"]
    for name, track in chosen:
        await render_track(
            name,
            track,
            provider,
            lead_in_seconds=arguments.lead_in_seconds,
        )
    return 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--only",
        choices=("live", "recap", "all"),
        default="all",
        help="render only the live track, only the recap track, or both",
    )
    parser.add_argument(
        "--lead-in-seconds",
        type=float,
        default=30.0,
        help="silence prepended to WAV files (default: 30)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="validate the JSON and print duration estimates without TTS calls",
    )
    return parser.parse_args()


if __name__ == "__main__":
    raise SystemExit(asyncio.run(run(parse_args())))
