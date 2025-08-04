# FFmpeg frame-to-video conversion
import os
os.system('ffmpeg -framerate 30 -i output/frame_%04d.jpg -c:v libx264 -r 30 -pix_fmt yuv420p output_video.mp4')