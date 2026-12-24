import os,subprocess
os.environ['OMP_NUM_THREADS']='1'
import sys;D=os.environ['FILM'];sys.path.insert(0,D)
from film import *; cv2.setNumThreads(1)
tot=int(round(DUR*FPS)); C_=45
for k in range((tot+C_-1)//C_):
    o=D+f'/seg/{k:03d}.mp4'
    try: fd=os.open(D+f'/seg/{k:03d}.lock',os.O_CREAT|os.O_EXCL)
    except FileExistsError: continue
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -threads 1 -crf 8 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -video_track_timescale 30000 {D}/seg/t{k:03d}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(k*C_,min(tot,(k+1)*C_)): p.stdin.write(np.ascontiguousarray(frame(i/FPS,ui=False)[...,::-1]).tobytes())
    p.stdin.close()
    if p.wait()==0: os.rename(D+f'/seg/t{k:03d}.mp4',o)
