#!/usr/bin/python
import subprocess
import os
import time
import click

@click.command(name="hls-download")
@click.argument("m3u8_url")
@click.argument("output_name", required=False)
@click.option("--preview", type=str, help="Download only a preview (duration, e.g. '30s', '2m', '00:01:00')")
@click.option("--reencode", is_flag=True, help="Reencode to H.264 for compatibility")
def download_hls(m3u8_url: str, output_name: str, preview: str, reencode: bool):
    """
    Download an HLS (m3u8) video.

    By default: copies AV1+AAC directly into MP4.
    With --reencode: converts AV1 → H.264, AAC stays AAC.
    """

    if not output_name:
        output_name = f"video_{int(time.time())}.mp4"

    output_file = os.path.abspath(output_name)

    # Step 1: download raw AV1+AAC into MP4
    click.echo(f"[*] Downloading stream to {output_file} ...")
    dl_cmd = ["ffmpeg"]
    if preview:
        dl_cmd += ["-t", preview]
    dl_cmd += [
        "-i", m3u8_url,
        "-map", "0",   # grab all streams
        "-c", "copy",
        output_file
    ]
    subprocess.run(dl_cmd, check=True)

    # Step 2: reencode if requested
    if reencode:
        re_file = os.path.splitext(output_file)[0] + "-h264.mp4"
        click.echo(f"[*] Reencoding {output_file} → {re_file} ...")
        re_cmd = [
            "ffmpeg", "-i", output_file,
            "-c:v", "libx264",
            "-c:a", "aac", "-b:a", "192k",
            re_file
        ]
        subprocess.run(re_cmd, check=True)
        click.secho(f"[+] Saved reencoded file as {re_file}", fg="green")
    else:
        click.secho(f"[+] Saved as {output_file}", fg="green")


def main():
    download_hls()


if __name__ == "__main__":
    main()
