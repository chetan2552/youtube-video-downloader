import yt_dlp
import os


def download_youtube_videos_from_file(file_path="links.txt", output_path="."):
    # Ensure output directory exists
    os.makedirs(output_path, exist_ok=True)

    # Read links from file
    try:
        with open(file_path, "r") as f:
            urls = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}")
        return

    if not urls:
        print("❌ No URLs found in the file.")
        return

    print(f"📥 Found {len(urls)} video(s) to download...\n")

    # yt-dlp configuration
    ydl_opts = {
        # Best video + best audio
        "format": "bv*+ba/best",

        # Output filename
        "outtmpl": os.path.join(output_path, "%(title)s.%(ext)s"),

        # Force MP4 container
        "merge_output_format": "mp4",

        # Fix audio compatibility (VERY IMPORTANT)
        "postprocessor_args": [
            "-c:v", "copy",
            "-c:a", "aac"
        ],

        # Optional: suppress warnings
        "quiet": False,
        "noplaylist": True,
    }

    # Download videos
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        for idx, url in enumerate(urls, start=1):
            print(f"\n🔽 [{idx}/{len(urls)}] Downloading: {url}")
            try:
                ydl.download([url])
                print("✅ Done")
            except Exception as e:
                print(f"❌ Failed: {e}")


if __name__ == "__main__":
    download_youtube_videos_from_file("links.txt", "downloads")