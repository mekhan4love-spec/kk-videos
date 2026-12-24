import sys,subprocess,os;D=os.environ['FILM'];sys.path.insert(0,D)
from film import *
lang,out=sys.argv[1],sys.argv[2]; cv2.setNumThreads(1)
VB=min(16000,int(92e6*8/DUR/1000)-270)  # kbit/s ceiling so that the finished file stays under 94 MB
d=subprocess.Popen(f'ffmpeg -v error -f concat -safe 0 -i {D}/seg/list.txt -f rawvideo -pix_fmt bgr24 -vf scale=in_color_matrix=bt709 -'.split(),stdout=subprocess.PIPE,bufsize=1<<24)
e=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -i {D}/au/mix.wav -map 0:v -map 1:a -c:v libx264 -preset medium -crf 17 -maxrate {VB}k -bufsize {VB}k -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -c:a aac -b:a 256k -movflags +faststart -shortest {out}.tmp.mp4'.split(),stdin=subprocess.PIPE)
i=0;n=1080*1920*3
while True:
    b=d.stdout.read(n)
    if len(b)<n:break
    im=np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy(); t=i/FPS; captions(overlay(im,t,lang),t,CAPS[lang]); e.stdin.write(np.ascontiguousarray(im[...,::-1]).tobytes()); i+=1
e.stdin.close(); assert e.wait()==0; os.rename(out+'.tmp.mp4',out+'.mp4'); print(lang,i)
