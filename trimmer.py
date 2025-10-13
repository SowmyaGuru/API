import subprocess

def trim_video(input_path, output_path, start_time, end_time):
    ffmpeg_path = r"C:\Users\GSowmya\Downloads\ffmpeg-8.0-essentials_build\ffmpeg-8.0-essentials_build\bin\ffmpeg.exe"

    command = [
        ffmpeg_path,  # use full path to ffmpeg.exe
        "-i", input_path,
        "-ss", start_time,
        "-to", end_time,
        "-c:v", "libx264",
        "-c:a", "aac",
        output_path
    ]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True
        )
        print("FFmpeg stdout:", result.stdout)
        print("FFmpeg stderr:", result.stderr)
        return output_path
    except subprocess.CalledProcessError as e:
        print("FFmpeg error:", e.stderr)
        return None
